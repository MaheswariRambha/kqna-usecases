"""
Pipeline Service for Business Semantics Operations.

Handles orchestration between ontology generation and business semantics agents.
"""

import logging
from typing import Dict, Any, Optional, AsyncGenerator
from dataclasses import dataclass, field

try:
    from google.adk.runners import Runner
    from google.adk.sessions import InMemorySessionService
    from google.genai import types
    ADK_AVAILABLE = True
except ImportError:
    ADK_AVAILABLE = False

logger = logging.getLogger(__name__)


@dataclass
class AgentEvent:
    """Single event from agent execution."""
    event_type: str  # "message", "function_call", "function_response", "thought", "status"
    author: str
    content: Optional[str] = None
    function_calls: list = field(default_factory=list)
    function_responses: list = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class AgentResult:
    """Result from running a business semantics agent."""
    success: bool
    response: str = ""
    error: Optional[str] = None
    session_id: Optional[str] = None
    events: list = None


class BusinessSemanticsService:
    """Service for running business semantics analysis."""
    
    def __init__(self):
        self._runners: Dict[str, Runner] = {}
        self._session_service: Optional[InMemorySessionService] = None
    
    def _get_session_service(self) -> "InMemorySessionService":
        """Get or create session service."""
        if not ADK_AVAILABLE:
            raise Exception("ADK not available. Install with: pip install google-adk")
        
        if self._session_service is None:
            self._session_service = InMemorySessionService()
            logger.info("InMemorySessionService initialized for pipeline")
        
        return self._session_service
    
    def _get_runner(self, agent_id: str) -> "Runner":
        """Get or create runner for specified agent."""
        if not ADK_AVAILABLE:
            raise Exception("ADK not available. Install with: pip install google-adk")
        
        if agent_id not in self._runners:
            # Import the agent
            if agent_id == "biz_semantics_genv2":
                try:
                    from agents.biz_semantics_genv2.agent import root_agent
                    
                    session_service = self._get_session_service()
                    self._runners[agent_id] = Runner(
                        agent=root_agent,
                        app_name=agent_id,
                        session_service=session_service
                    )
                    logger.info(f"Runner initialized for {agent_id}")
                except ImportError as e:
                    raise Exception(f"Could not import agent {agent_id}: {e}")
            else:
                raise Exception(f"Unknown agent: {agent_id}")
        
        return self._runners[agent_id]
    
    async def run_agent(
        self, 
        query: str, 
        agent_id: str = "biz_semantics_genv2",
        user_id: str = "pipeline_user"
    ) -> AgentResult:
        """
        Run the business semantics agent with the given query.
        
        Args:
            query: The analysis query including file paths
            agent_id: ID of the agent to run
            user_id: User ID for the session
            
        Returns:
            AgentResult with success status and response
        """
        try:
            logger.info(f"Running agent {agent_id} for user {user_id}")
            
            # Get components
            session_service = self._get_session_service()
            runner = self._get_runner(agent_id)
            
            # Create session
            session = await session_service.create_session(
                app_name=agent_id,
                user_id=user_id
            )
            
            logger.info(f"Created session {session.id} for agent {agent_id}")
            
            # Create message
            message = types.Content(
                role="user",
                parts=[types.Part(text=query)]
            )
            
            # Run agent and collect response
            response_text = ""
            events = []
            
            async for event in runner.run_async(
                user_id=session.user_id,
                session_id=session.id,
                new_message=message
            ):
                # Collect events for debugging
                event_info = {
                    "author": getattr(event, "author", "unknown"),
                    "content": None
                }
                
                if hasattr(event, "content") and event.content:
                    if hasattr(event.content, "parts"):
                        parts_text = []
                        for part in event.content.parts:
                            if hasattr(part, "text") and part.text:
                                parts_text.append(part.text)
                                response_text += part.text
                        
                        event_info["content"] = "\n".join(parts_text) if parts_text else None
                
                events.append(event_info)
            
            logger.info(f"Agent {agent_id} completed. Response length: {len(response_text)}")
            
            return AgentResult(
                success=True,
                response=response_text,
                session_id=session.id,
                events=events
            )
            
        except Exception as e:
            logger.error(f"Agent {agent_id} failed: {str(e)}", exc_info=True)
            
            return AgentResult(
                success=False,
                error=str(e)
            )
    
    def _event_to_agent_event(self, event) -> AgentEvent:
        """Convert an ADK event to an AgentEvent object."""
        author = getattr(event, "author", "unknown")
        content = None
        function_calls = []
        function_responses = []
        event_type = "message"
        
        if hasattr(event, "content") and event.content:
            if hasattr(event.content, "parts"):
                parts_text = []
                for part in event.content.parts:
                    # Text content
                    if hasattr(part, "text") and part.text:
                        parts_text.append(part.text)
                    
                    # Function calls
                    if hasattr(part, "function_call") and part.function_call:
                        fc = part.function_call
                        function_calls.append({
                            "name": fc.name,
                            "args": dict(fc.args) if fc.args else {}
                        })
                        event_type = "function_call"
                    
                    # Function responses
                    if hasattr(part, "function_response") and part.function_response:
                        fr = part.function_response
                        response_str = str(fr.response)
                        # Truncate large responses
                        if len(response_str) > 2000:
                            response_str = response_str[:2000] + "... [truncated]"
                        function_responses.append({
                            "name": fr.name,
                            "response": response_str
                        })
                        event_type = "function_response"
                
                content = "\n".join(parts_text) if parts_text else None
        
        # Determine event type based on author
        if author and "Agent" in author:
            if not function_calls and not function_responses:
                event_type = "thought"
        
        return AgentEvent(
            event_type=event_type,
            author=author,
            content=content,
            function_calls=function_calls,
            function_responses=function_responses
        )
    
    async def run_agent_streaming(
        self,
        query: str,
        agent_id: str = "biz_semantics_genv2",
        user_id: str = "pipeline_user"
    ) -> AsyncGenerator[AgentEvent, None]:
        """
        Run the business semantics agent with streaming events.
        
        Yields AgentEvent objects as they occur during agent execution.
        
        Args:
            query: The analysis query including file paths
            agent_id: ID of the agent to run
            user_id: User ID for the session
            
        Yields:
            AgentEvent objects for each event during execution
        """
        try:
            logger.info(f"Starting streaming agent {agent_id} for user {user_id}")
            
            # Yield start event
            yield AgentEvent(
                event_type="status",
                author="system",
                content=f"Starting agent: {agent_id}"
            )
            
            # Get components
            session_service = self._get_session_service()
            runner = self._get_runner(agent_id)
            
            # Create session
            session = await session_service.create_session(
                app_name=agent_id,
                user_id=user_id
            )
            
            logger.info(f"Created session {session.id} for agent {agent_id}")
            
            yield AgentEvent(
                event_type="status",
                author="system",
                content=f"Session created: {session.id}",
                metadata={"session_id": session.id}
            )
            
            # Create message
            message = types.Content(
                role="user",
                parts=[types.Part(text=query)]
            )
            
            # Run agent and yield events
            async for event in runner.run_async(
                user_id=session.user_id,
                session_id=session.id,
                new_message=message
            ):
                agent_event = self._event_to_agent_event(event)
                yield agent_event
            
            # Yield completion event
            yield AgentEvent(
                event_type="status",
                author="system",
                content="Agent completed successfully",
                metadata={"session_id": session.id, "success": True}
            )
            
            logger.info(f"Streaming agent {agent_id} completed")
            
        except Exception as e:
            logger.error(f"Streaming agent {agent_id} failed: {str(e)}", exc_info=True)
            
            yield AgentEvent(
                event_type="error",
                author="system",
                content=f"Agent failed: {str(e)}",
                metadata={"error": str(e)}
            )
    
    async def cleanup_session(self, session_id: str):
        """Clean up a session (placeholder for future implementation)."""
        logger.info(f"Session cleanup requested for {session_id}")
        # Could implement session cleanup here if needed
        pass
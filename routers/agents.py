"""
FastAPI Router for Agent Operations.

Exposes endpoints for managing ADK agents, sessions, and agent interactions.
Supports multiple agents via a unified session database with agent_id tracking.
"""

import os
import uuid
import json
import logging
from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import StreamingResponse
from typing import List, Optional, Dict, Any, AsyncGenerator
from pydantic import BaseModel

try:
    import aiosqlite
    AIOSQLITE_AVAILABLE = True
except ImportError:
    AIOSQLITE_AVAILABLE = False

try:
    from google.adk.runners import Runner
    from google.adk.sessions import DatabaseSessionService
    from google.adk.events import Event
    from google.genai import types
    ADK_AVAILABLE = True
except ImportError:
    ADK_AVAILABLE = False

logger = logging.getLogger(__name__)

# Configure console logging
if not logger.handlers:
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.DEBUG)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    logger.setLevel(logging.DEBUG)

# Session database configuration
SESSION_DB_PATH = os.getenv("SESSION_DB_PATH", "./sessions.db")
SESSION_SERVICE_URI = f"sqlite+aiosqlite:///{SESSION_DB_PATH}"

# =============================================================================
# AGENT REGISTRY - Add new agents here
# =============================================================================
AVAILABLE_AGENTS: Dict[str, Dict[str, Any]] = {}

# Import biz_semantics_genv2 agent
try:
    from agents.biz_semantics_genv2 import root_agent as biz_sem_agent
    AVAILABLE_AGENTS["biz_semantics_genv2"] = {
        "agent": biz_sem_agent,
        "name": "Business Semantics Generator V2",
        "description": "Analyzes ontologies and generates business semantic and glue ontologies",
        "sub_agents": ["LoaderAgent", "AnalyzerAgent", "BizSemGeneratorAgent", "GlueGeneratorAgent", "SaverAgent"],
        "workflow": [
            "1. Load TTL and JSON files",
            "2. Analyze ontology for business semantics",
            "3. Generate business semantic TTL",
            "4. Generate glue ontology TTL",
            "5. Save both files with proper naming"
        ]
    }
    logger.info("Loaded agent: biz_semantics_genv2")
except ImportError as e:
    logger.warning(f"Could not import biz_semantics_genv2: {e}")

# Add more agents here as they become available:
# try:
#     from agents.another_agent import root_agent as another_agent
#     AVAILABLE_AGENTS["another_agent"] = {
#         "agent": another_agent,
#         "name": "Another Agent",
#         "description": "Description here",
#         "sub_agents": [],
#         "workflow": []
#     }
# except ImportError as e:
#     logger.warning(f"Could not import another_agent: {e}")

# =============================================================================
# Global state for runners (per agent)
# =============================================================================
_session_service: Optional["DatabaseSessionService"] = None
_runners: Dict[str, "Runner"] = {}

router = APIRouter(prefix="/agents", tags=["Agent Operations"])


# =============================================================================
# Pydantic Models
# =============================================================================
class SessionInfo(BaseModel):
    id: str
    agent_id: str
    user_id: str
    created_at: Optional[str] = None
    updated_at: Optional[str] = None


class AgentInfo(BaseModel):
    id: str
    name: str
    description: str
    sub_agents: List[str] = []
    workflow: List[str] = []
    status: str


class ChatRequest(BaseModel):
    """Request model for chat endpoints."""
    message: str
    agent_id: str = "biz_semantics_genv2"
    user_id: str = "default_user"
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    """Response model for synchronous chat."""
    session_id: str
    agent_id: str
    user_id: str
    response: str
    events: List[Dict[str, Any]] = []


class CreateSessionRequest(BaseModel):
    """Request model for session creation."""
    agent_id: str = "biz_semantics_genv2"
    user_id: str = "default_user"


# =============================================================================
# Database Initialization
# =============================================================================
async def init_session_db():
    """
    Initialize custom tables for agent-session mapping.
    
    Note: The ADK's DatabaseSessionService manages its own 'sessions' table.
    We create a separate 'agent_session_mapping' table to track which agent owns which session.
    """
    if not AIOSQLITE_AVAILABLE:
        logger.warning("aiosqlite not available, session persistence disabled")
        return
    
    try:
        async with aiosqlite.connect(SESSION_DB_PATH) as db:
            # Create agent_session_mapping table to track agent ownership
            # This is separate from ADK's sessions table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS agent_session_mapping (
                    session_id TEXT PRIMARY KEY,
                    agent_id TEXT NOT NULL,
                    user_id TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create index on agent_id for faster lookups
            await db.execute("""
                CREATE INDEX IF NOT EXISTS idx_mapping_agent_id ON agent_session_mapping(agent_id)
            """)
            
            # Create index on user_id for faster lookups
            await db.execute("""
                CREATE INDEX IF NOT EXISTS idx_mapping_user_id ON agent_session_mapping(user_id)
            """)
            
            # Create events table for storing conversation history
            await db.execute("""
                CREATE TABLE IF NOT EXISTS agent_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id TEXT NOT NULL,
                    agent_id TEXT NOT NULL,
                    author TEXT,
                    content TEXT,
                    event_type TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create index on session_id for faster event lookups
            await db.execute("""
                CREATE INDEX IF NOT EXISTS idx_agent_events_session_id ON agent_events(session_id)
            """)
            
            await db.commit()
            logger.info(f"Agent session database initialized at {SESSION_DB_PATH}")
    except Exception as e:
        logger.error(f"Failed to initialize session database: {e}")
        raise


# =============================================================================
# Runner Management
# =============================================================================
def get_session_service() -> "DatabaseSessionService":
    """Get or create the shared session service."""
    global _session_service
    
    if not ADK_AVAILABLE:
        raise HTTPException(status_code=500, detail="ADK not installed. Run: pip install google-adk")
    
    if _session_service is None:
        _session_service = DatabaseSessionService(db_url=SESSION_SERVICE_URI)
        logger.info("DatabaseSessionService initialized")
    
    return _session_service


def get_runner(agent_id: str) -> "Runner":
    """Get or create the ADK runner for a specific agent."""
    global _runners
    
    if not ADK_AVAILABLE:
        raise HTTPException(status_code=500, detail="ADK not installed. Run: pip install google-adk")
    
    if agent_id not in AVAILABLE_AGENTS:
        available = list(AVAILABLE_AGENTS.keys())
        raise HTTPException(
            status_code=404, 
            detail=f"Agent '{agent_id}' not found. Available agents: {available}"
        )
    
    if agent_id not in _runners:
        session_service = get_session_service()
        agent_config = AVAILABLE_AGENTS[agent_id]
        
        _runners[agent_id] = Runner(
            agent=agent_config["agent"],
            app_name=agent_id,
            session_service=session_service,
        )
        logger.info(f"Runner initialized for agent: {agent_id}")
    
    return _runners[agent_id]


# =============================================================================
# Event Processing Utilities
# =============================================================================
def event_to_dict(event: "Event") -> Dict[str, Any]:
    """Convert an ADK Event to a serializable dictionary."""
    event_dict = {
        "author": getattr(event, "author", "unknown"),
        "invocation_id": getattr(event, "invocation_id", None),
        "content": None,
        "function_calls": [],
        "function_responses": [],
        "event_type": "unknown"
    }
    
    if hasattr(event, "content") and event.content:
        if hasattr(event.content, "parts"):
            parts_text = []
            for part in event.content.parts:
                # Text content
                if hasattr(part, "text") and part.text:
                    parts_text.append(part.text)
                
                # Function calls
                if hasattr(part, "function_call") and part.function_call:
                    event_dict["function_calls"].append({
                        "name": part.function_call.name,
                        "args": dict(part.function_call.args) if part.function_call.args else {}
                    })
                
                # Function responses
                if hasattr(part, "function_response") and part.function_response:
                    response_str = str(part.function_response.response)
                    # Truncate large responses for SSE
                    if len(response_str) > 1000:
                        response_str = response_str[:1000] + "... [truncated]"
                    event_dict["function_responses"].append({
                        "name": part.function_response.name,
                        "response": response_str
                    })
            
            event_dict["content"] = "\n".join(parts_text) if parts_text else None
    
    # Determine event type
    if event_dict["function_calls"]:
        event_dict["event_type"] = "function_call"
    elif event_dict["function_responses"]:
        event_dict["event_type"] = "function_response"
    elif event_dict["content"]:
        event_dict["event_type"] = "message"
    
    return event_dict


async def generate_sse_events(
    runner: "Runner",
    agent_id: str,
    user_id: str,
    session_id: str,
    user_content: "types.Content"
) -> AsyncGenerator[str, None]:
    """Generate SSE events from ADK runner execution."""
    try:
        # Send start event
        start_data = {
            "session_id": session_id,
            "agent_id": agent_id,
            "user_id": user_id
        }
        yield f"event: start\ndata: {json.dumps(start_data)}\n\n"
        
        # Stream events from the ADK runner
        async for event in runner.run_async(
            user_id=user_id,
            session_id=session_id,
            new_message=user_content
        ):
            event_dict = event_to_dict(event)
            event_dict["agent_id"] = agent_id
            event_dict["session_id"] = session_id
            
            event_type = event_dict.pop("event_type", "event")
            yield f"event: {event_type}\ndata: {json.dumps(event_dict)}\n\n"
        
        # Send completion event
        complete_data = {
            "session_id": session_id,
            "agent_id": agent_id,
            "status": "complete"
        }
        yield f"event: complete\ndata: {json.dumps(complete_data)}\n\n"
        
    except Exception as e:
        logger.error(f"SSE generation error for agent {agent_id}: {e}")
        error_data = {"error": str(e), "agent_id": agent_id, "session_id": session_id}
        yield f"event: error\ndata: {json.dumps(error_data)}\n\n"


# =============================================================================
# Session Management Helpers
# =============================================================================
async def record_session_in_db(session_id: str, agent_id: str, user_id: str):
    """Record a session in the agent_session_mapping table."""
    if not AIOSQLITE_AVAILABLE:
        return
    
    try:
        async with aiosqlite.connect(SESSION_DB_PATH) as db:
            await db.execute(
                """INSERT OR REPLACE INTO agent_session_mapping (session_id, agent_id, user_id, updated_at)
                   VALUES (?, ?, ?, CURRENT_TIMESTAMP)""",
                (session_id, agent_id, user_id)
            )
            await db.commit()
    except Exception as e:
        logger.warning(f"Failed to record session in DB: {e}")


# =============================================================================
# API Endpoints
# =============================================================================

@router.get("/", response_model=Dict[str, Any])
async def list_agents():
    """List all available agents."""
    agents_list = []
    for agent_id, config in AVAILABLE_AGENTS.items():
        agents_list.append(AgentInfo(
            id=agent_id,
            name=config["name"],
            description=config["description"],
            sub_agents=config.get("sub_agents", []),
            workflow=config.get("workflow", []),
            status="available"
        ))
    
    return {
        "agents": [a.model_dump() for a in agents_list],
        "total": len(agents_list),
        "adk_available": ADK_AVAILABLE,
        "aiosqlite_available": AIOSQLITE_AVAILABLE
    }


@router.get("/health")
async def agents_health():
    """Check health of agent services."""
    return {
        "status": "healthy",
        "service": "agent-operations",
        "adk_available": ADK_AVAILABLE,
        "aiosqlite_available": AIOSQLITE_AVAILABLE,
        "available_agents": list(AVAILABLE_AGENTS.keys()),
        "total_agents": len(AVAILABLE_AGENTS)
    }


@router.get("/{agent_id}/info", response_model=AgentInfo)
async def get_agent_info(agent_id: str):
    """Get detailed information about a specific agent."""
    if agent_id not in AVAILABLE_AGENTS:
        raise HTTPException(
            status_code=404,
            detail=f"Agent '{agent_id}' not found. Available: {list(AVAILABLE_AGENTS.keys())}"
        )
    
    config = AVAILABLE_AGENTS[agent_id]
    return AgentInfo(
        id=agent_id,
        name=config["name"],
        description=config["description"],
        sub_agents=config.get("sub_agents", []),
        workflow=config.get("workflow", []),
        status="available"
    )


@router.post("/chat", response_model=ChatResponse)
async def chat_with_agent(request: ChatRequest):
    """
    Send a message to an agent and get a response (synchronous).
    
    Specify which agent to use via the `agent_id` field in the request body.
    If no session_id is provided, a new session will be created.
    
    For real-time streaming, use POST /chat/stream instead.
    """
    try:
        runner = get_runner(request.agent_id)
        session_service = get_session_service()
        
        # Create or use existing session
        session_id = request.session_id or str(uuid.uuid4())
        
        # Get or create session via ADK
        session = await session_service.get_session(
            app_name=request.agent_id,
            user_id=request.user_id,
            session_id=session_id
        )
        
        if session is None:
            session = await session_service.create_session(
                app_name=request.agent_id,
                user_id=request.user_id,
                session_id=session_id
            )
            # Also record in our custom table with agent_id
            await record_session_in_db(session_id, request.agent_id, request.user_id)
            logger.info(f"Created new session {session_id} for agent {request.agent_id}, user {request.user_id}")
        
        # Create the user message content
        user_content = types.Content(
            role="user",
            parts=[types.Part(text=request.message)]
        )
        
        # Run the agent
        events = []
        final_response = ""
        
        async for event in runner.run_async(
            user_id=request.user_id,
            session_id=session_id,
            new_message=user_content
        ):
            event_dict = event_to_dict(event)
            events.append(event_dict)
            
            # Capture the final text response
            if event_dict["author"] != "user" and event_dict["content"]:
                final_response = event_dict["content"]
        
        logger.info(f"Agent {request.agent_id} responded to session {session_id}")
        
        return ChatResponse(
            session_id=session_id,
            agent_id=request.agent_id,
            user_id=request.user_id,
            response=final_response,
            events=events
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in chat with agent {request.agent_id}: {e}")
        raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")


@router.post("/chat/stream")
async def chat_with_agent_stream(request: ChatRequest):
    """
    Send a message to an agent and receive streaming SSE responses.
    
    Specify which agent to use via the `agent_id` field in the request body.
    
    Event types:
    - `start`: Processing started (includes session_id, agent_id, user_id)
    - `message`: Text response from agent
    - `function_call`: Agent is calling a tool/function
    - `function_response`: Result from tool/function call
    - `complete`: Processing finished
    - `error`: An error occurred
    
    Example curl:
    ```bash
    curl -X POST http://localhost:8000/api/agents/chat/stream \\
      -H "Content-Type: application/json" \\
      -d '{"message": "Hello", "agent_id": "biz_semantics_genv2", "user_id": "user1"}'
    ```
    
    Example JavaScript:
    ```javascript
    const response = await fetch('/api/agents/chat/stream', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            message: 'Analyze my ontology',
            agent_id: 'biz_semantics_genv2',
            user_id: 'user1'
        })
    });
    
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    
    while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        console.log(decoder.decode(value));
    }
    ```
    """
    try:
        runner = get_runner(request.agent_id)
        session_service = get_session_service()
        
        # Create or use existing session
        session_id = request.session_id or str(uuid.uuid4())
        
        # Get or create session
        session = await session_service.get_session(
            app_name=request.agent_id,
            user_id=request.user_id,
            session_id=session_id
        )
        
        if session is None:
            session = await session_service.create_session(
                app_name=request.agent_id,
                user_id=request.user_id,
                session_id=session_id
            )
            await record_session_in_db(session_id, request.agent_id, request.user_id)
            logger.info(f"Created new session {session_id} for agent {request.agent_id}, user {request.user_id}")
        
        # Create the user message content
        user_content = types.Content(
            role="user",
            parts=[types.Part(text=request.message)]
        )
        
        return StreamingResponse(
            generate_sse_events(runner, request.agent_id, request.user_id, session_id, user_content),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no",  # Disable nginx buffering
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in stream chat with agent {request.agent_id}: {e}")
        raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")


@router.post("/sessions/create")
async def create_session(request: CreateSessionRequest):
    """Create a new session for a specific agent."""
    try:
        runner = get_runner(request.agent_id)
        session_service = get_session_service()
        session_id = str(uuid.uuid4())
        
        session = await session_service.create_session(
            app_name=request.agent_id,
            user_id=request.user_id,
            session_id=session_id
        )
        
        # Record in our custom table with agent_id
        await record_session_in_db(session_id, request.agent_id, request.user_id)
        
        logger.info(f"Created session {session_id} for agent {request.agent_id}, user {request.user_id}")
        
        return {
            "session_id": session_id,
            "agent_id": request.agent_id,
            "user_id": request.user_id,
            "status": "created"
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error creating session: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to create session: {str(e)}")


@router.get("/sessions/{user_id}", response_model=List[SessionInfo])
async def list_user_sessions(
    user_id: str,
    agent_id: Optional[str] = Query(None, description="Filter by agent ID")
):
    """
    List all sessions for a specific user.
    
    Optionally filter by agent_id to get sessions for a specific agent.
    """
    if not AIOSQLITE_AVAILABLE:
        raise HTTPException(status_code=500, detail="aiosqlite not installed")
    
    sessions = []
    try:
        if os.path.exists(SESSION_DB_PATH):
            async with aiosqlite.connect(SESSION_DB_PATH) as db:
                db.row_factory = aiosqlite.Row
                
                if agent_id:
                    query = """
                        SELECT session_id, agent_id, user_id, created_at, updated_at 
                        FROM agent_session_mapping 
                        WHERE user_id = ? AND agent_id = ?
                        ORDER BY created_at DESC
                    """
                    params = (user_id, agent_id)
                else:
                    query = """
                        SELECT session_id, agent_id, user_id, created_at, updated_at 
                        FROM agent_session_mapping 
                        WHERE user_id = ?
                        ORDER BY created_at DESC
                    """
                    params = (user_id,)
                
                async with db.execute(query, params) as cursor:
                    rows = await cursor.fetchall()
                    for row in rows:
                        sessions.append(SessionInfo(
                            id=row['session_id'],
                            agent_id=row['agent_id'],
                            user_id=row['user_id'],
                            created_at=row['created_at'] if 'created_at' in row.keys() else None,
                            updated_at=row['updated_at'] if 'updated_at' in row.keys() else None
                        ))
        
        logger.info(f"Listed {len(sessions)} sessions for user {user_id}" + (f", agent {agent_id}" if agent_id else ""))
    except Exception as e:
        logger.error(f"Error listing sessions: {e}")
        raise HTTPException(status_code=500, detail=f"Error listing sessions: {str(e)}")
    
    return sessions


@router.get("/sessions/{user_id}/{session_id}")
async def get_session_details(user_id: str, session_id: str):
    """Get details and events for a specific session."""
    if not AIOSQLITE_AVAILABLE:
        raise HTTPException(status_code=500, detail="aiosqlite not installed")
    
    try:
        if not os.path.exists(SESSION_DB_PATH):
            raise HTTPException(status_code=404, detail="Session database not found")
        
        async with aiosqlite.connect(SESSION_DB_PATH) as db:
            db.row_factory = aiosqlite.Row
            
            # Get session info from our mapping table
            async with db.execute(
                "SELECT * FROM agent_session_mapping WHERE session_id = ? AND user_id = ?",
                (session_id, user_id)
            ) as cursor:
                session_row = await cursor.fetchone()
                if not session_row:
                    raise HTTPException(status_code=404, detail="Session not found")
            
            # Get events for this session
            events = []
            try:
                async with db.execute(
                    "SELECT * FROM agent_events WHERE session_id = ? ORDER BY timestamp ASC",
                    (session_id,)
                ) as cursor:
                    event_rows = await cursor.fetchall()
                    events = [dict(row) for row in event_rows]
            except Exception:
                pass  # Events table might be empty
            
            logger.info(f"Retrieved session {session_id} for user {user_id}")
            return {
                "session": dict(session_row),
                "events": events
            }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting session details: {e}")
        raise HTTPException(status_code=500, detail=f"Error getting session details: {str(e)}")


@router.delete("/sessions/{user_id}/{session_id}")
async def delete_session(user_id: str, session_id: str):
    """Delete a specific session and its events."""
    if not AIOSQLITE_AVAILABLE:
        raise HTTPException(status_code=500, detail="aiosqlite not installed")
    
    try:
        if not os.path.exists(SESSION_DB_PATH):
            raise HTTPException(status_code=404, detail="Session database not found")
        
        async with aiosqlite.connect(SESSION_DB_PATH) as db:
            # Check if session exists in our mapping table
            async with db.execute(
                "SELECT session_id, agent_id FROM agent_session_mapping WHERE session_id = ? AND user_id = ?",
                (session_id, user_id)
            ) as cursor:
                row = await cursor.fetchone()
                if not row:
                    raise HTTPException(status_code=404, detail="Session not found")
                agent_id = row[1]
            
            # Delete events first
            await db.execute(
                "DELETE FROM agent_events WHERE session_id = ?",
                (session_id,)
            )
            
            # Delete from our mapping table
            await db.execute(
                "DELETE FROM agent_session_mapping WHERE session_id = ? AND user_id = ?",
                (session_id, user_id)
            )
            
            await db.commit()
            logger.info(f"Deleted session {session_id} for user {user_id}, agent {agent_id}")
            
            return {
                "status": "deleted",
                "session_id": session_id,
                "agent_id": agent_id
            }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting session: {e}")
        raise HTTPException(status_code=500, detail=f"Error deleting session: {str(e)}")


@router.get("/sessions/by-agent/{agent_id}", response_model=List[SessionInfo])
async def list_sessions_by_agent(agent_id: str):
    """List all sessions for a specific agent (across all users)."""
    if not AIOSQLITE_AVAILABLE:
        raise HTTPException(status_code=500, detail="aiosqlite not installed")
    
    if agent_id not in AVAILABLE_AGENTS:
        raise HTTPException(
            status_code=404,
            detail=f"Agent '{agent_id}' not found. Available: {list(AVAILABLE_AGENTS.keys())}"
        )
    
    sessions = []
    try:
        if os.path.exists(SESSION_DB_PATH):
            async with aiosqlite.connect(SESSION_DB_PATH) as db:
                db.row_factory = aiosqlite.Row
                
                async with db.execute(
                    """
                    SELECT session_id, agent_id, user_id, created_at, updated_at 
                    FROM agent_session_mapping 
                    WHERE agent_id = ?
                    ORDER BY created_at DESC
                    """,
                    (agent_id,)
                ) as cursor:
                    rows = await cursor.fetchall()
                    for row in rows:
                        sessions.append(SessionInfo(
                            id=row['session_id'],
                            agent_id=row['agent_id'],
                            user_id=row['user_id'],
                            created_at=row['created_at'] if 'created_at' in row.keys() else None,
                            updated_at=row['updated_at'] if 'updated_at' in row.keys() else None
                        ))
        
        logger.info(f"Listed {len(sessions)} sessions for agent {agent_id}")
    except Exception as e:
        logger.error(f"Error listing sessions by agent: {e}")
        raise HTTPException(status_code=500, detail=f"Error listing sessions: {str(e)}")
    
    return sessions

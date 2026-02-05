"""
FastAPI Router for Streaming Pipeline Operations (AG-UI Protocol).

Provides orchestrated workflows with real-time event streaming:
- Schema → Ontology Generation → Business Semantics Analysis

Events are streamed in AG-UI protocol format for CopilotKit compatibility.
Uses Server-Sent Events (SSE) for real-time updates.

Endpoints nested under /ontology/pipeline/stream:
- /ontology/pipeline/stream/generate        - Stream pipeline from JSON body
- /ontology/pipeline/stream/generate/upload - Stream pipeline from file upload
"""

import os
import uuid
import json
import time
import logging
import asyncio
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional, AsyncGenerator
from fastapi import APIRouter, HTTPException, UploadFile, File, Form, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from enum import Enum

from models.schema import SchemaRequest
from services.ontology_generator import generate_ontology_from_schema
from services.pipeline_service import BusinessSemanticsService, AgentEvent
from services.gcs_client import GCSClient
from services.ontology_combiner import combine_ttl_files

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/ontology/pipeline/stream", tags=["Ontology Pipeline Streaming"])

ASSETS_DIR = os.getenv("ASSETS_DIR", "assets/ontologies")


# =============================================================================
# AG-UI Protocol Event Types
# =============================================================================

class EventType(str, Enum):
    """AG-UI Protocol Event Types."""
    # Lifecycle events
    RUN_STARTED = "RUN_STARTED"
    RUN_FINISHED = "RUN_FINISHED"
    RUN_ERROR = "RUN_ERROR"
    
    # Text message events
    TEXT_MESSAGE_START = "TEXT_MESSAGE_START"
    TEXT_MESSAGE_CONTENT = "TEXT_MESSAGE_CONTENT"
    TEXT_MESSAGE_END = "TEXT_MESSAGE_END"
    
    # State events
    STATE_SNAPSHOT = "STATE_SNAPSHOT"
    STATE_DELTA = "STATE_DELTA"
    
    # Tool/Step events
    TOOL_CALL_START = "TOOL_CALL_START"
    TOOL_CALL_ARGS = "TOOL_CALL_ARGS"
    TOOL_CALL_END = "TOOL_CALL_END"
    TOOL_CALL_RESULT = "TOOL_CALL_RESULT"
    
    # Custom pipeline events
    STEP_START = "STEP_START"
    STEP_PROGRESS = "STEP_PROGRESS"
    STEP_COMPLETE = "STEP_COMPLETE"


# =============================================================================
# Request/Response Models
# =============================================================================

class StreamingPipelineRequest(BaseModel):
    """Request model for streaming pipeline operations."""
    domain: str
    schemas: list
    user_email: Optional[str] = None
    agent_id: str = "biz_semantics_genv2"
    user_id: str = "pipeline_user"
    cleanup_temp_files: bool = True


# =============================================================================
# AG-UI Event Helpers
# =============================================================================

def create_event(
    event_type: EventType,
    data: Dict[str, Any],
    message_id: Optional[str] = None,
    run_id: Optional[str] = None,
    thread_id: Optional[str] = None
) -> str:
    """
    Create an AG-UI protocol compliant event.
    
    Returns SSE-formatted string: "data: {json}\n\n"
    """
    event = {
        "type": event_type.value,
        "timestamp": int(time.time() * 1000),
        **data
    }
    
    if message_id:
        event["messageId"] = message_id
    if run_id:
        event["runId"] = run_id
    if thread_id:
        event["threadId"] = thread_id
    
    return f"data: {json.dumps(event)}\n\n"


def create_text_message_start(message_id: str, role: str = "assistant") -> str:
    """Create TEXT_MESSAGE_START event."""
    return create_event(
        EventType.TEXT_MESSAGE_START,
        {"role": role},
        message_id=message_id
    )


def create_text_message_content(message_id: str, delta: str) -> str:
    """Create TEXT_MESSAGE_CONTENT event."""
    return create_event(
        EventType.TEXT_MESSAGE_CONTENT,
        {"delta": delta},
        message_id=message_id
    )


def create_text_message_end(message_id: str) -> str:
    """Create TEXT_MESSAGE_END event."""
    return create_event(
        EventType.TEXT_MESSAGE_END,
        {},
        message_id=message_id
    )


def create_run_started(run_id: str, thread_id: str) -> str:
    """Create RUN_STARTED event."""
    return create_event(
        EventType.RUN_STARTED,
        {},
        run_id=run_id,
        thread_id=thread_id
    )


def create_run_finished(run_id: str, thread_id: str, result: Dict[str, Any]) -> str:
    """Create RUN_FINISHED event."""
    return create_event(
        EventType.RUN_FINISHED,
        {"result": result},
        run_id=run_id,
        thread_id=thread_id
    )


def create_run_error(run_id: str, thread_id: str, error: str) -> str:
    """Create RUN_ERROR event."""
    return create_event(
        EventType.RUN_ERROR,
        {"error": error},
        run_id=run_id,
        thread_id=thread_id
    )


def create_state_snapshot(snapshot: Dict[str, Any]) -> str:
    """Create STATE_SNAPSHOT event."""
    return create_event(
        EventType.STATE_SNAPSHOT,
        {"snapshot": snapshot}
    )


def create_state_delta(delta: list) -> str:
    """Create STATE_DELTA event with JSON Patch operations."""
    return create_event(
        EventType.STATE_DELTA,
        {"delta": delta}
    )


def create_tool_call_start(tool_call_id: str, tool_name: str, parent_message_id: Optional[str] = None) -> str:
    """Create TOOL_CALL_START event."""
    data = {"toolCallName": tool_name}
    if parent_message_id:
        data["parentMessageId"] = parent_message_id
    return create_event(
        EventType.TOOL_CALL_START,
        {"toolCallId": tool_call_id, **data}
    )


def create_tool_call_end(tool_call_id: str) -> str:
    """Create TOOL_CALL_END event."""
    return create_event(
        EventType.TOOL_CALL_END,
        {"toolCallId": tool_call_id}
    )


def create_tool_call_result(tool_call_id: str, content: str, message_id: Optional[str] = None) -> str:
    """Create TOOL_CALL_RESULT event."""
    return create_event(
        EventType.TOOL_CALL_RESULT,
        {
            "toolCallId": tool_call_id,
            "content": content,
            "role": "tool"
        },
        message_id=message_id
    )


def create_step_event(
    event_type: EventType,
    step_number: int,
    step_name: str,
    details: Optional[Dict[str, Any]] = None
) -> str:
    """Create custom step progress event."""
    data = {
        "step": step_number,
        "stepName": step_name,
        **(details or {})
    }
    return create_event(event_type, data)


# =============================================================================
# Agent Event Helpers
# =============================================================================

def create_agent_thought_event(
    thought_id: str,
    author: str,
    content: str,
    parent_message_id: Optional[str] = None
) -> str:
    """Create an agent thought/reasoning event."""
    data = {
        "thoughtId": thought_id,
        "author": author,
        "content": content,
        "eventKind": "agent_thought"
    }
    if parent_message_id:
        data["parentMessageId"] = parent_message_id
    return create_event(EventType.TEXT_MESSAGE_CONTENT, data)


def create_agent_function_call_event(
    call_id: str,
    function_name: str,
    function_args: Dict[str, Any],
    author: str,
    parent_message_id: Optional[str] = None
) -> str:
    """Create an agent function call event."""
    return create_event(
        EventType.TOOL_CALL_START,
        {
            "toolCallId": call_id,
            "toolCallName": function_name,
            "author": author,
            "args": function_args,
            "eventKind": "agent_function_call",
            "parentMessageId": parent_message_id
        }
    )


def create_agent_function_response_event(
    call_id: str,
    function_name: str,
    response: str,
    parent_message_id: Optional[str] = None
) -> str:
    """Create an agent function response event."""
    return create_event(
        EventType.TOOL_CALL_RESULT,
        {
            "toolCallId": call_id,
            "toolCallName": function_name,
            "content": response,
            "role": "tool",
            "eventKind": "agent_function_response",
            "parentMessageId": parent_message_id
        }
    )


def agent_event_to_sse(
    agent_event: "AgentEvent",
    parent_message_id: str,
    event_counter: int
) -> list[str]:
    """
    Convert an AgentEvent to one or more SSE events.
    
    Returns a list of SSE-formatted strings.
    """
    events = []
    event_id = f"agent-{event_counter}-{uuid.uuid4().hex[:6]}"
    
    if agent_event.event_type == "thought" and agent_event.content:
        # Agent is thinking/reasoning
        events.append(create_text_message_content(
            parent_message_id,
            f"\n  💭 **{agent_event.author}**: {agent_event.content}\n"
        ))
    
    elif agent_event.event_type == "message" and agent_event.content:
        # Regular message from agent
        events.append(create_text_message_content(
            parent_message_id,
            f"\n  📝 **{agent_event.author}**: {agent_event.content}\n"
        ))
    
    elif agent_event.event_type == "function_call":
        # Agent is calling a function/tool
        for i, fc in enumerate(agent_event.function_calls):
            call_id = f"{event_id}-fc-{i}"
            events.append(create_agent_function_call_event(
                call_id=call_id,
                function_name=fc.get("name", "unknown"),
                function_args=fc.get("args", {}),
                author=agent_event.author,
                parent_message_id=parent_message_id
            ))
            # Also add a text message for visibility
            args_preview = json.dumps(fc.get("args", {}))[:100]
            events.append(create_text_message_content(
                parent_message_id,
                f"\n  🔧 **{agent_event.author}** calling `{fc.get('name', 'unknown')}`\n"
            ))
    
    elif agent_event.event_type == "function_response":
        # Function/tool returned a result
        for i, fr in enumerate(agent_event.function_responses):
            call_id = f"{event_id}-fr-{i}"
            response_preview = fr.get("response", "")[:500]
            events.append(create_agent_function_response_event(
                call_id=call_id,
                function_name=fr.get("name", "unknown"),
                response=response_preview,
                parent_message_id=parent_message_id
            ))
            # Also add a text message for visibility
            events.append(create_text_message_content(
                parent_message_id,
                f"\n  ✅ `{fr.get('name', 'unknown')}` returned result\n"
            ))
    
    elif agent_event.event_type == "status":
        # Status update from agent system
        if agent_event.content:
            events.append(create_text_message_content(
                parent_message_id,
                f"\n  ℹ️ {agent_event.content}\n"
            ))
    
    elif agent_event.event_type == "error":
        # Error from agent
        if agent_event.content:
            events.append(create_text_message_content(
                parent_message_id,
                f"\n  ❌ **Error**: {agent_event.content}\n"
            ))
    
    return events


# =============================================================================
# Streaming Pipeline Implementation
# =============================================================================

async def _stream_business_semantics_pipeline(
    schema_data: dict,
    agent_id: str = "biz_semantics_genv2",
    user_id: str = "pipeline_user",
    cleanup_temp_files: bool = True
) -> AsyncGenerator[str, None]:
    """
    Stream the business semantics pipeline with AG-UI protocol events.
    
    Yields SSE-formatted events as the pipeline progresses.
    """
    pipeline_id = str(uuid.uuid4())[:8]
    thread_id = f"pipeline-{pipeline_id}"
    run_id = f"run-{pipeline_id}"
    start_time = time.time()
    timing = {}
    
    domain = schema_data.get("domain", "unknown")
    
    # Initialize state
    pipeline_state = {
        "pipelineId": pipeline_id,
        "domain": domain,
        "status": "initializing",
        "currentStep": 0,
        "totalSteps": 6,
        "files": {},
        "timing": {},
        "error": None
    }
    
    try:
        # =============================================================================
        # RUN STARTED
        # =============================================================================
        yield create_run_started(run_id, thread_id)
        yield create_state_snapshot(pipeline_state)
        
        # Start message
        msg_id = f"msg-{uuid.uuid4().hex[:8]}"
        yield create_text_message_start(msg_id, "assistant")
        yield create_text_message_content(msg_id, f"🚀 Starting ontology pipeline for domain: **{domain}**\n\n")
        
        logger.info(f"Starting streaming pipeline {pipeline_id} for domain: {domain}")
        
        # =============================================================================
        # Step 1: Generate Base Ontology TTL
        # =============================================================================
        step1_start = time.time()
        pipeline_state["currentStep"] = 1
        pipeline_state["status"] = "generating_base_ontology"
        
        yield create_state_delta([
            {"op": "replace", "path": "/currentStep", "value": 1},
            {"op": "replace", "path": "/status", "value": "generating_base_ontology"}
        ])
        
        tool_id_1 = f"tool-step1-{uuid.uuid4().hex[:8]}"
        yield create_tool_call_start(tool_id_1, "generate_base_ontology", msg_id)
        yield create_text_message_content(msg_id, "**Step 1/6:** Generating base ontology TTL...\n")
        
        # Run synchronous generation in executor to not block
        loop = asyncio.get_event_loop()
        base_ttl_path = await loop.run_in_executor(
            None,
            generate_ontology_from_schema,
            schema_data,
            ASSETS_DIR
        )
        
        if not os.path.exists(base_ttl_path):
            raise Exception(f"Failed to generate base ontology at {base_ttl_path}")
        
        step1_time = time.time() - step1_start
        timing["step1_generate_base_ttl"] = step1_time
        pipeline_state["timing"]["step1"] = step1_time
        pipeline_state["files"]["base_ttl"] = str(base_ttl_path)
        
        yield create_tool_call_result(
            tool_id_1,
            json.dumps({"path": str(base_ttl_path), "duration": f"{step1_time:.2f}s"})
        )
        yield create_tool_call_end(tool_id_1)
        yield create_text_message_content(msg_id, f"  ✅ Base TTL generated: `{Path(base_ttl_path).name}` ({step1_time:.2f}s)\n\n")
        
        logger.info(f"Pipeline {pipeline_id}: Base TTL generated at {base_ttl_path}")
        
        # =============================================================================
        # Step 2: Prepare JSON Schema File for Agent
        # =============================================================================
        step2_start = time.time()
        pipeline_state["currentStep"] = 2
        pipeline_state["status"] = "preparing_schema"
        
        yield create_state_delta([
            {"op": "replace", "path": "/currentStep", "value": 2},
            {"op": "replace", "path": "/status", "value": "preparing_schema"}
        ])
        
        yield create_text_message_content(msg_id, "**Step 2/6:** Preparing schema for agent...\n")
        
        temp_json_path = None
        try:
            temp_dir = Path(ASSETS_DIR)
            temp_dir.mkdir(parents=True, exist_ok=True)
            
            temp_json_path = temp_dir / f"temp_schema_{pipeline_id}.json"
            with open(temp_json_path, 'w') as f:
                json.dump(schema_data, f, indent=2)
            
            step2_time = time.time() - step2_start
            timing["step2_prepare_temp_files"] = step2_time
            pipeline_state["timing"]["step2"] = step2_time
            
            yield create_text_message_content(msg_id, f"  ✅ Schema file prepared ({step2_time:.2f}s)\n\n")
            
            logger.info(f"Pipeline {pipeline_id}: Temp schema created at {temp_json_path}")
            
            # =============================================================================
            # Step 3: Run Business Semantics Agent (with streaming events)
            # =============================================================================
            step3_start = time.time()
            pipeline_state["currentStep"] = 3
            pipeline_state["status"] = "running_agent"
            
            yield create_state_delta([
                {"op": "replace", "path": "/currentStep", "value": 3},
                {"op": "replace", "path": "/status", "value": "running_agent"}
            ])
            
            tool_id_3 = f"tool-step3-{uuid.uuid4().hex[:8]}"
            yield create_tool_call_start(tool_id_3, "business_semantics_agent", msg_id)
            yield create_text_message_content(msg_id, "**Step 3/6:** Running business semantics agent...\n")
            yield create_text_message_content(msg_id, "  🤖 Agent is analyzing business concepts and relationships...\n\n")
            
            # Create a dedicated message stream for agent events
            agent_msg_id = f"agent-{uuid.uuid4().hex[:8]}"
            yield create_text_message_start(agent_msg_id, "assistant")
            yield create_text_message_content(agent_msg_id, "### Agent Activity Stream\n\n")
            
            biz_service = BusinessSemanticsService()
            
            agent_query = f"""
            Analyze the business semantics from these files:
            
            TTL file: {os.path.abspath(base_ttl_path)}
            JSON schema file: {os.path.abspath(temp_json_path)}
            
            Generate complete business semantic and glue ontologies.
            Focus on extracting business concepts, rules, and relationships.
            """
            
            # Use streaming agent execution
            agent_event_counter = 0
            agent_success = True
            agent_error = None
            final_agent_response = ""
            
            try:
                async for agent_event in biz_service.run_agent_streaming(
                    query=agent_query,
                    agent_id=agent_id,
                    user_id=user_id
                ):
                    agent_event_counter += 1
                    
                    # Convert agent event to SSE events and yield them
                    sse_events = agent_event_to_sse(agent_event, agent_msg_id, agent_event_counter)
                    for sse_event in sse_events:
                        yield sse_event
                    
                    # Track final response content
                    if agent_event.content and agent_event.event_type in ("message", "thought"):
                        final_agent_response += agent_event.content + "\n"
                    
                    # Check for errors
                    if agent_event.event_type == "error":
                        agent_success = False
                        agent_error = agent_event.content
                        
            except Exception as e:
                agent_success = False
                agent_error = str(e)
                yield create_text_message_content(agent_msg_id, f"\n❌ **Agent Error**: {str(e)}\n")
            
            # End agent message stream
            yield create_text_message_content(agent_msg_id, "\n---\n")
            yield create_text_message_end(agent_msg_id)
            
            if not agent_success:
                raise Exception(f"Business semantics agent failed: {agent_error}")
            
            step3_time = time.time() - step3_start
            timing["step3_run_agent"] = step3_time
            pipeline_state["timing"]["step3"] = step3_time
            
            # Truncate agent response for display
            agent_response_preview = final_agent_response[:200] + "..." if len(final_agent_response) > 200 else final_agent_response
            
            yield create_tool_call_result(
                tool_id_3,
                json.dumps({
                    "success": True, 
                    "duration": f"{step3_time:.2f}s", 
                    "events_count": agent_event_counter,
                    "preview": agent_response_preview
                })
            )
            yield create_tool_call_end(tool_id_3)
            yield create_text_message_content(msg_id, f"\n  ✅ Agent completed analysis ({step3_time:.2f}s, {agent_event_counter} events)\n\n")
            
            logger.info(f"Pipeline {pipeline_id}: Agent completed with {agent_event_counter} events")
            
            # =============================================================================
            # Step 4: Locate Generated Files
            # =============================================================================
            step4_start = time.time()
            pipeline_state["currentStep"] = 4
            pipeline_state["status"] = "locating_files"
            
            yield create_state_delta([
                {"op": "replace", "path": "/currentStep", "value": 4},
                {"op": "replace", "path": "/status", "value": "locating_files"}
            ])
            
            yield create_text_message_content(msg_id, "**Step 4/6:** Locating generated files...\n")
            
            assets_path = Path(ASSETS_DIR)
            bizsem_files = list(assets_path.glob("*_bizsem.ttl"))
            glue_files = list(assets_path.glob("*_glue.ttl"))
            
            bizsem_path = max(bizsem_files, key=lambda p: p.stat().st_mtime) if bizsem_files else None
            glue_path = max(glue_files, key=lambda p: p.stat().st_mtime) if glue_files else None
            
            files_found = []
            if bizsem_path and bizsem_path.exists():
                pipeline_state["files"]["business_semantics"] = str(bizsem_path)
                files_found.append(f"business_semantics: `{bizsem_path.name}`")
            if glue_path and glue_path.exists():
                pipeline_state["files"]["glue_mapping"] = str(glue_path)
                files_found.append(f"glue_mapping: `{glue_path.name}`")
            
            step4_time = time.time() - step4_start
            timing["step4_locate_files"] = step4_time
            pipeline_state["timing"]["step4"] = step4_time
            
            if files_found:
                yield create_text_message_content(msg_id, f"  ✅ Found {len(files_found)} files:\n")
                for f in files_found:
                    yield create_text_message_content(msg_id, f"    - {f}\n")
            else:
                yield create_text_message_content(msg_id, "  ⚠️ No additional files found\n")
            
            yield create_text_message_content(msg_id, "\n")
            
            logger.info(f"Pipeline {pipeline_id}: Files located - bizsem: {bizsem_path}, glue: {glue_path}")
            
            # =============================================================================
            # Step 5: Combine Ontologies
            # =============================================================================
            step5_start = time.time()
            pipeline_state["currentStep"] = 5
            pipeline_state["status"] = "combining_ontologies"
            combined_ontology = None
            
            yield create_state_delta([
                {"op": "replace", "path": "/currentStep", "value": 5},
                {"op": "replace", "path": "/status", "value": "combining_ontologies"}
            ])
            
            if bizsem_path and bizsem_path.exists() and glue_path and glue_path.exists():
                tool_id_5 = f"tool-step5-{uuid.uuid4().hex[:8]}"
                yield create_tool_call_start(tool_id_5, "combine_ontologies", msg_id)
                yield create_text_message_content(msg_id, "**Step 5/6:** Combining ontologies...\n")
                yield create_text_message_content(msg_id, "  🔗 Merging base + business semantics + glue TTL...\n")
                
                try:
                    result = await loop.run_in_executor(
                        None,
                        combine_ttl_files,
                        [base_ttl_path, bizsem_path, glue_path]
                    )
                    
                    combined_ttl_content = result["content"]
                    content_lines = combined_ttl_content.split('\n')
                    
                    # Save combined file
                    base_filename = Path(base_ttl_path).stem
                    combined_filename = f"{base_filename}_combined.ttl"
                    combined_path = Path(ASSETS_DIR) / combined_filename
                    
                    with open(combined_path, 'w') as f:
                        f.write(combined_ttl_content)
                    
                    # Upload to GCS
                    gcs_path = None
                    try:
                        gcs_path = GCSClient.upload_ttl(
                            content=combined_ttl_content,
                            filename=combined_filename,
                            subfolder=domain
                        )
                        yield create_text_message_content(msg_id, f"  ☁️ Uploaded to GCS: `{gcs_path}`\n")
                    except Exception as gcs_error:
                        logger.warning(f"Pipeline {pipeline_id}: GCS upload failed: {gcs_error}")
                        yield create_text_message_content(msg_id, f"  ⚠️ GCS upload skipped (local file saved)\n")
                    
                    combined_ontology = {
                        "message": "Ontologies combined successfully",
                        **result,
                        "combined_file_path": str(combined_path),
                        "combined_file_size": combined_path.stat().st_size,
                        "gcs_path": gcs_path,
                        "total_lines": len(content_lines)
                    }
                    
                    pipeline_state["files"]["combined_ontology"] = str(combined_path)
                    
                    yield create_tool_call_result(
                        tool_id_5,
                        json.dumps({
                            "path": str(combined_path),
                            "triples": result.get("combined_triples", "N/A"),
                            "gcs_path": gcs_path
                        })
                    )
                    yield create_tool_call_end(tool_id_5)
                    yield create_text_message_content(
                        msg_id,
                        f"  ✅ Combined ontology created: `{combined_filename}` "
                        f"({result.get('combined_triples', 'N/A')} triples)\n\n"
                    )
                    
                except Exception as e:
                    logger.error(f"Pipeline {pipeline_id}: Combine failed: {e}")
                    yield create_text_message_content(msg_id, f"  ❌ Failed to combine: {str(e)}\n\n")
            else:
                yield create_text_message_content(msg_id, "**Step 5/6:** Skipping combine (missing files)\n\n")
            
            step5_time = time.time() - step5_start
            timing["step5_combine_ontologies"] = step5_time
            pipeline_state["timing"]["step5"] = step5_time
            
            # =============================================================================
            # Step 6: Finalize Response
            # =============================================================================
            step6_start = time.time()
            pipeline_state["currentStep"] = 6
            pipeline_state["status"] = "finalizing"
            
            yield create_state_delta([
                {"op": "replace", "path": "/currentStep", "value": 6},
                {"op": "replace", "path": "/status", "value": "finalizing"}
            ])
            
            yield create_text_message_content(msg_id, "**Step 6/6:** Finalizing...\n")
            
            # Calculate final stats
            schemas = schema_data.get("schemas", [])
            table_count = len(schemas)
            column_count = sum(len(schema.get('columns', [])) for schema in schemas)
            
            total_time = time.time() - start_time
            timing["total_pipeline_time"] = total_time
            
            step6_time = time.time() - step6_start
            timing["step6_prepare_response"] = step6_time
            pipeline_state["timing"]["step6"] = step6_time
            pipeline_state["timing"]["total"] = total_time
            
            # Build final result
            files = dict(pipeline_state["files"])
            
            result = {
                "status": "success",
                "pipeline_id": pipeline_id,
                "files": files,
                "combined_ontology": combined_ontology,
                "metadata": {
                    "pipeline_id": pipeline_id,
                    "domain": domain,
                    "table_count": table_count,
                    "column_count": column_count,
                    "generated_at": datetime.now().isoformat(),
                    "files_generated": len(files)
                },
                "timing": timing
            }
            
            pipeline_state["status"] = "completed"
            
            # Final summary message
            yield create_text_message_content(msg_id, "\n---\n\n")
            yield create_text_message_content(msg_id, "## ✅ Pipeline Complete!\n\n")
            yield create_text_message_content(msg_id, f"**Domain:** {domain}\n")
            yield create_text_message_content(msg_id, f"**Tables processed:** {table_count}\n")
            yield create_text_message_content(msg_id, f"**Columns processed:** {column_count}\n")
            yield create_text_message_content(msg_id, f"**Files generated:** {len(files)}\n")
            yield create_text_message_content(msg_id, f"**Total time:** {total_time:.2f}s\n\n")
            
            yield create_text_message_content(msg_id, "### Generated Files:\n")
            for key, path in files.items():
                yield create_text_message_content(msg_id, f"- **{key}:** `{Path(path).name}`\n")
            
            yield create_text_message_end(msg_id)
            
            # Final state snapshot
            yield create_state_snapshot(pipeline_state)
            
            # Run finished
            yield create_run_finished(run_id, thread_id, result)
            
            logger.info(f"Pipeline {pipeline_id}: Completed successfully with {len(files)} files")
            
        finally:
            # Cleanup temporary files
            if cleanup_temp_files and temp_json_path and temp_json_path.exists():
                try:
                    temp_json_path.unlink()
                    logger.info(f"Pipeline {pipeline_id}: Cleaned up temp file")
                except Exception as e:
                    logger.warning(f"Pipeline {pipeline_id}: Cleanup failed: {e}")
    
    except Exception as e:
        total_time = time.time() - start_time
        
        logger.error(f"Pipeline {pipeline_id} failed: {str(e)}", exc_info=True)
        
        # Send error events
        error_msg_id = f"msg-error-{uuid.uuid4().hex[:8]}"
        yield create_text_message_start(error_msg_id, "assistant")
        yield create_text_message_content(error_msg_id, f"\n\n## ❌ Pipeline Failed\n\n")
        yield create_text_message_content(error_msg_id, f"**Error:** {str(e)}\n")
        yield create_text_message_content(error_msg_id, f"**Duration:** {total_time:.2f}s\n")
        yield create_text_message_end(error_msg_id)
        
        pipeline_state["status"] = "error"
        pipeline_state["error"] = str(e)
        yield create_state_snapshot(pipeline_state)
        
        yield create_run_error(run_id, thread_id, str(e))


# =============================================================================
# API Endpoints
# =============================================================================

@router.post("/generate")
async def stream_business_semantics_pipeline(request: StreamingPipelineRequest):
    """
    Stream the ontology pipeline with AG-UI protocol events.
    
    Complete pipeline: JSON Schema → Base TTL → Business Semantics + Glue TTL → Combined TTL
    
    Events are streamed in real-time using Server-Sent Events (SSE).
    Compatible with CopilotKit and AG-UI protocol consumers.
    
    Event types emitted:
    - RUN_STARTED: Pipeline initialization
    - TEXT_MESSAGE_START/CONTENT/END: Progress updates
    - TOOL_CALL_START/END/RESULT: Step execution details
    - STATE_SNAPSHOT/STATE_DELTA: Pipeline state updates
    - RUN_FINISHED/RUN_ERROR: Pipeline completion
    """
    schema_data = {
        "domain": request.domain,
        "schemas": request.schemas,
        "user_email": request.user_email
    }
    
    return StreamingResponse(
        _stream_business_semantics_pipeline(
            schema_data=schema_data,
            agent_id=request.agent_id,
            user_id=request.user_id,
            cleanup_temp_files=request.cleanup_temp_files
        ),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",  # Disable nginx buffering
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "*"
        }
    )


@router.post("/generate/upload")
async def stream_business_semantics_pipeline_from_file(
    file: UploadFile = File(..., description="JSON schema file"),
    agent_id: str = Form(default="biz_semantics_genv2", description="Agent ID to use"),
    user_id: str = Form(default="pipeline_user", description="User ID for agent session"),
    cleanup_temp_files: bool = Form(default=True, description="Whether to cleanup temp files")
):
    """
    Stream the ontology pipeline from an uploaded JSON schema file.
    
    Complete pipeline: JSON Schema (file upload) → Base TTL → Business Semantics + Glue TTL → Combined TTL
    
    Events are streamed in real-time using Server-Sent Events (SSE).
    Compatible with CopilotKit and AG-UI protocol consumers.
    """
    if not file.filename.endswith('.json'):
        raise HTTPException(
            status_code=400,
            detail=f"File '{file.filename}' is not a JSON file. Only .json files are accepted"
        )
    
    try:
        content = await file.read()
        schema_data = json.loads(content.decode('utf-8'))
        
        if "domain" not in schema_data:
            raise HTTPException(status_code=400, detail="Missing required field: 'domain'")
        if "schemas" not in schema_data:
            raise HTTPException(status_code=400, detail="Missing required field: 'schemas'")
        
        return StreamingResponse(
            _stream_business_semantics_pipeline(
                schema_data=schema_data,
                agent_id=agent_id,
                user_id=user_id,
                cleanup_temp_files=cleanup_temp_files
            ),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no",
                "Access-Control-Allow-Origin": "*",
                "Access-Control-Allow-Headers": "*"
            }
        )
        
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f"Invalid JSON file: {str(e)}")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process schema file: {str(e)}")


@router.get("/health")
async def streaming_pipeline_health():
    """Health check for streaming pipeline service."""
    return {
        "status": "healthy",
        "protocol": "AG-UI",
        "transport": "SSE",
        "services": {
            "ontology_generator": "available",
            "business_semantics_agent": "available"
        }
    }

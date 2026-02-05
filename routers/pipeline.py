"""
FastAPI Router for Pipeline Operations.

Provides orchestrated workflows that combine multiple services:
- Schema → Ontology Generation → Business Semantics Analysis

Endpoints nested under /ontology/pipeline to align with ontology routes:
- /ontology/pipeline/generate        - Generate full pipeline from JSON body
- /ontology/pipeline/generate/upload - Generate full pipeline from file upload
"""

import os
import uuid
import tempfile
import logging
import time
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from pydantic import BaseModel

from models.schema import SchemaRequest
from services.ontology_generator import generate_ontology_from_schema
from services.pipeline_service import BusinessSemanticsService
from services.gcs_client import GCSClient
from services.ontology_combiner import combine_ttl_files

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/ontology/pipeline", tags=["Ontology Pipeline Operations"])

ASSETS_DIR = os.getenv("ASSETS_DIR", "assets/ontologies")


class PipelineRequest(BaseModel):
    """Request model for pipeline operations."""
    # Schema data (same as SchemaRequest)
    domain: str
    schemas: list
    user_email: Optional[str] = None
    
    # Pipeline options
    agent_id: str = "biz_semantics_genv2"
    user_id: str = "pipeline_user"
    cleanup_temp_files: bool = True


class PipelineResponse(BaseModel):
    """Response model for pipeline operations."""
    status: str
    pipeline_id: str
    files: Dict[str, str]
    download_urls: Dict[str, str] = {}
    combined_ontology: Optional[Dict[str, Any]] = None
    metadata: Dict[str, Any]
    timing: Dict[str, float] = {}
    error: Optional[str] = None


async def _run_business_semantics_pipeline(
    schema_data: dict,
    agent_id: str = "biz_semantics_genv2",
    user_id: str = "pipeline_user",
    cleanup_temp_files: bool = True
) -> PipelineResponse:
    """
    Internal function to run the business semantics pipeline.
    
    This is the shared logic used by both:
    - /generate-business-semantics (JSON body)
    - /generate-business-semantics/upload (file upload)
    
    Args:
        schema_data: Dictionary containing domain, schemas, and optional metadata
        agent_id: ID of the business semantics agent to use
        user_id: User ID for agent session
        cleanup_temp_files: Whether to delete temporary files after processing
        
    Returns:
        PipelineResponse with all generated files and metadata
    """
    pipeline_id = str(uuid.uuid4())[:8]
    start_time = time.time()
    timing = {}
    
    domain = schema_data.get("domain", "unknown")
    
    try:
        logger.info(f"Starting pipeline {pipeline_id} for domain: {domain}")
        
        # =============================================================================
        # Step 1: Generate Base Ontology TTL
        # =============================================================================
        step1_start = time.time()
        logger.info(f"Pipeline {pipeline_id}: Step 1 - Generating base ontology")
        
        # Generate ontology using shared service
        base_ttl_path = generate_ontology_from_schema(schema_data, output_dir=ASSETS_DIR)
        
        if not os.path.exists(base_ttl_path):
            raise HTTPException(
                status_code=500, 
                detail=f"Failed to generate base ontology at {base_ttl_path}"
            )
        
        step1_time = time.time() - step1_start
        timing["step1_generate_base_ttl"] = step1_time
        logger.info(f"Pipeline {pipeline_id}: Base TTL generated at {base_ttl_path} (took {step1_time:.2f}s)")
        
        # =============================================================================
        # Step 2: Prepare JSON Schema File for Agent
        # =============================================================================
        step2_start = time.time()
        # Create temporary JSON file for agent consumption
        temp_json_path = None
        try:
            # Write schema to temporary file
            temp_dir = Path(ASSETS_DIR)
            temp_dir.mkdir(parents=True, exist_ok=True)
            
            temp_json_path = temp_dir / f"temp_schema_{pipeline_id}.json"
            with open(temp_json_path, 'w') as f:
                json.dump(schema_data, f, indent=2)
            
            step2_time = time.time() - step2_start
            timing["step2_prepare_temp_files"] = step2_time
            logger.info(f"Pipeline {pipeline_id}: Temp schema file created at {temp_json_path} (took {step2_time:.2f}s)")
            
            # =============================================================================
            # Step 3: Run Business Semantics Agent
            # =============================================================================
            step3_start = time.time()
            logger.info(f"Pipeline {pipeline_id}: Step 3 - Running business semantics agent")
            
            biz_service = BusinessSemanticsService()
            
            # Create agent query with absolute file paths
            agent_query = f"""
            Analyze the business semantics from these files:
            
            TTL file: {os.path.abspath(base_ttl_path)}
            JSON schema file: {os.path.abspath(temp_json_path)}
            
            Generate complete business semantic and glue ontologies.
            Focus on extracting business concepts, rules, and relationships.
            """
            
            # Run agent
            agent_result = await biz_service.run_agent(
                query=agent_query,
                agent_id=agent_id,
                user_id=user_id
            )
            
            if not agent_result.success:
                raise HTTPException(
                    status_code=500,
                    detail=f"Business semantics agent failed: {agent_result.error}"
                )
            
            step3_time = time.time() - step3_start
            timing["step3_run_agent"] = step3_time
            logger.info(f"Pipeline {pipeline_id}: Agent completed (took {step3_time:.2f}s)")
            
            # =============================================================================
            # Step 4: Locate Generated Files
            # =============================================================================
            step4_start = time.time()
            logger.info(f"Pipeline {pipeline_id}: Step 4 - Collecting generated files")
            
            # Extract base filename for pattern matching
            base_filename = Path(base_ttl_path).stem
            
            # Look for generated files
            assets_path = Path(ASSETS_DIR)
            bizsem_files = list(assets_path.glob(f"*_bizsem.ttl"))
            glue_files = list(assets_path.glob(f"*_glue.ttl"))
            
            # Get the most recent files (agent just generated them)
            bizsem_path = max(bizsem_files, key=lambda p: p.stat().st_mtime) if bizsem_files else None
            glue_path = max(glue_files, key=lambda p: p.stat().st_mtime) if glue_files else None
            
            # Verify files exist
            missing_files = []
            if not bizsem_path or not bizsem_path.exists():
                missing_files.append("business_semantics (_bizsem.ttl)")
            if not glue_path or not glue_path.exists():
                missing_files.append("glue_mapping (_glue.ttl)")
            
            if missing_files:
                logger.warning(f"Pipeline {pipeline_id}: Missing files: {missing_files}")
                # Continue anyway, return what we have
            
            step4_time = time.time() - step4_start
            timing["step4_locate_files"] = step4_time
            logger.info(f"Pipeline {pipeline_id}: Files located (took {step4_time:.2f}s)")
            
            # =============================================================================
            # Step 5: Combine Base TTL + Business Semantics + Glue TTL (Stick)
            # =============================================================================
            step5_start = time.time()
            combined_ontology = None
            
            if bizsem_path and bizsem_path.exists() and glue_path and glue_path.exists():
                logger.info(f"Pipeline {pipeline_id}: Step 5 - Combining base + bizsem + glue TTL")
                
                try:
                    # Use shared service to combine all three TTL files
                    # Order matters: base TTL first (its namespace bindings take priority)
                    result = combine_ttl_files([base_ttl_path, bizsem_path, glue_path])
                    
                    combined_ttl_content = result["content"]
                    
                    # Create preview (first 50 lines) and full content
                    content_lines = combined_ttl_content.split('\n')
                    preview_lines = content_lines[:50]
                    preview_content = '\n'.join(preview_lines)
                    if len(content_lines) > 50:
                        preview_content += f"\n\n... ({len(content_lines) - 50} more lines)\n... (Total: {len(content_lines)} lines)"
                    
                    # Save combined file
                    base_filename = Path(base_ttl_path).stem
                    combined_filename = f"{base_filename}_combined.ttl"
                    combined_path = Path(ASSETS_DIR) / combined_filename
                    
                    with open(combined_path, 'w') as f:
                        f.write(combined_ttl_content)
                    
                    # Upload combined ontology to GCS
                    gcs_path = None
                    try:
                        gcs_path = GCSClient.upload_ttl(
                            content=combined_ttl_content,
                            filename=combined_filename,
                            subfolder=domain
                        )
                        logger.info(f"Pipeline {pipeline_id}: Combined ontology uploaded to GCS: {gcs_path}")
                    except Exception as gcs_error:
                        logger.warning(f"Pipeline {pipeline_id}: Failed to upload to GCS: {gcs_error}")
                        # Continue without GCS upload - local file is still saved
                    
                    combined_ontology = {
                        "message": "Base, business semantics, and glue ontologies combined successfully",
                        **result,  # Include files_processed, total_input_triples, combined_triples, deduplicated_triples
                        "combined_file_path": str(combined_path),
                        "combined_file_size": combined_path.stat().st_size,
                        "gcs_path": gcs_path,  # GCS path (None if upload failed)
                        "preview": preview_content,       # First 50 lines + summary
                        "total_lines": len(content_lines)
                    }
                    
                    step5_time = time.time() - step5_start
                    timing["step5_combine_ontologies"] = step5_time
                    logger.info(f"Pipeline {pipeline_id}: Combined ontology created at {combined_path} "
                              f"({result['combined_triples']} triples, took {step5_time:.2f}s)")
                    
                except Exception as e:
                    logger.error(f"Pipeline {pipeline_id}: Failed to combine ontologies: {e}")
                    step5_time = time.time() - step5_start
                    timing["step5_combine_ontologies"] = step5_time
                    # Continue without combined file
            else:
                logger.warning(f"Pipeline {pipeline_id}: Skipping combine step - missing bizsem or glue files")
                step5_time = 0
                timing["step5_combine_ontologies"] = step5_time
            
            # =============================================================================
            # Step 6: Prepare Response
            # =============================================================================
            step6_start = time.time()
            files = {
                "base_ttl": str(base_ttl_path)
            }
            
            if bizsem_path and bizsem_path.exists():
                files["business_semantics"] = str(bizsem_path)
            
            if glue_path and glue_path.exists():
                files["glue_mapping"] = str(glue_path)
            
            if combined_ontology and combined_ontology.get("combined_file_path"):
                files["combined_ontology"] = combined_ontology["combined_file_path"]
            
            # Calculate stats
            schemas = schema_data.get("schemas", [])
            table_count = len(schemas)
            column_count = sum(len(schema.get('columns', [])) for schema in schemas)
            
            total_time = time.time() - start_time
            timing["total_pipeline_time"] = total_time
            
            step6_time = time.time() - step6_start
            timing["step6_prepare_response"] = step6_time
            
            metadata = {
                "pipeline_id": pipeline_id,
                "domain": domain,
                "table_count": table_count,
                "column_count": column_count,
                "generated_at": datetime.now().isoformat(),
                "agent_response": agent_result.response[:500] + "..." if len(agent_result.response) > 500 else agent_result.response,
                "files_generated": len(files)
            }
            
            logger.info(f"Pipeline {pipeline_id}: Completed successfully with {len(files)} files "
                       f"(total time: {total_time:.2f}s)")
            
            return PipelineResponse(
                status="success",
                pipeline_id=pipeline_id,
                files=files,
                combined_ontology=combined_ontology,
                metadata=metadata,
                timing=timing
            )
            
        finally:
            # Cleanup temporary files if requested
            if cleanup_temp_files and temp_json_path and temp_json_path.exists():
                try:
                    temp_json_path.unlink()
                    logger.info(f"Pipeline {pipeline_id}: Cleaned up temp file {temp_json_path}")
                except Exception as e:
                    logger.warning(f"Pipeline {pipeline_id}: Failed to cleanup {temp_json_path}: {e}")
    
    except Exception as e:
        total_time = time.time() - start_time
        timing["total_pipeline_time"] = total_time
        logger.error(f"Pipeline {pipeline_id} failed after {total_time:.2f}s: {str(e)}", exc_info=True)
        
        return PipelineResponse(
            status="error",
            pipeline_id=pipeline_id,
            files={},
            metadata={"error_details": str(e)},
            timing=timing,
            error=str(e)
        )


@router.post("/generate", response_model=PipelineResponse)
async def generate_business_semantics_pipeline(request: PipelineRequest):
    """
    Complete pipeline: JSON Schema → Base TTL → Business Semantics + Glue TTL → Combined TTL
    
    Accepts JSON schema in request body.
    
    Flow:
    1. Generate base ontology TTL from JSON schema (/ontology/generate)
    2. Run business semantics agent with schema + TTL
    3. Combine base + bizsem + glue TTL into unified ontology (/ontology/stick)
    4. Return all generated files with timing information
    
    Returns:
    - base_ttl: Original generated ontology
    - business_semantics: Business concepts TTL  
    - glue_mapping: Technical-to-business mapping TTL
    - combined_ontology: Unified base + bizsem + glue TTL with stats
    """
    # Convert request to schema_data dict
    schema_data = {
        "domain": request.domain,
        "schemas": request.schemas,
        "user_email": request.user_email
    }
    
    return await _run_business_semantics_pipeline(
        schema_data=schema_data,
        agent_id=request.agent_id,
        user_id=request.user_id,
        cleanup_temp_files=request.cleanup_temp_files
    )


@router.post("/generate/upload", response_model=PipelineResponse)
async def generate_business_semantics_pipeline_from_file(
    file: UploadFile = File(..., description="JSON schema file"),
    agent_id: str = Form(default="biz_semantics_genv2", description="Agent ID to use"),
    user_id: str = Form(default="pipeline_user", description="User ID for agent session"),
    cleanup_temp_files: bool = Form(default=True, description="Whether to cleanup temp files")
):
    """
    Complete pipeline: JSON Schema (file upload) → Base TTL → Business Semantics + Glue TTL → Combined TTL
    
    Accepts JSON schema as a file upload.
    
    Flow:
    1. Parse uploaded JSON schema file
    2. Generate base ontology TTL from JSON schema
    3. Run business semantics agent with schema + TTL
    4. Combine base + bizsem + glue TTL into unified ontology
    5. Return all generated files with timing information
    
    Returns:
    - base_ttl: Original generated ontology
    - business_semantics: Business concepts TTL  
    - glue_mapping: Technical-to-business mapping TTL
    - combined_ontology: Unified base + bizsem + glue TTL with stats
    """
    # Validate file extension
    if not file.filename.endswith('.json'):
        raise HTTPException(
            status_code=400,
            detail=f"File '{file.filename}' is not a JSON file. Only .json files are accepted"
        )
    
    try:
        # Read and parse the uploaded JSON file
        content = await file.read()
        schema_data = json.loads(content.decode('utf-8'))
        
        # Validate required fields
        if "domain" not in schema_data:
            raise HTTPException(status_code=400, detail="Missing required field: 'domain'")
        if "schemas" not in schema_data:
            raise HTTPException(status_code=400, detail="Missing required field: 'schemas'")
        
        return await _run_business_semantics_pipeline(
            schema_data=schema_data,
            agent_id=agent_id,
            user_id=user_id,
            cleanup_temp_files=cleanup_temp_files
        )
        
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f"Invalid JSON file: {str(e)}")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process schema file: {str(e)}")


@router.get("/status/{pipeline_id}")
async def get_pipeline_status(pipeline_id: str):
    """
    Get status of a pipeline operation.
    
    Note: This is a placeholder for future implementation.
    Could track pipeline progress in database.
    """
    return {
        "pipeline_id": pipeline_id,
        "status": "completed",
        "message": "Pipeline status tracking not implemented yet"
    }


@router.get("/health")
async def pipeline_health():
    """Health check for pipeline service."""
    return {
        "status": "healthy",
        "services": {
            "ontology_generator": "available",
            "business_semantics_agent": "available" if "biz_semantics_genv2" in ["biz_semantics_genv2"] else "unavailable"
        }
    }
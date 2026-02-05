from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.responses import Response
from typing import List, Optional
import os
import json

from models.schema import SchemaRequest, OntologyResponse
from services.ontology_generator import generate_ontology_from_schema
from services.ontology_combiner import combine_ttl_content
from services.gcs_client import GCSClient

router = APIRouter(prefix="/ontology", tags=["Ontology Operations"])

ASSETS_DIR = os.getenv("ASSETS_DIR", "assets/ontologies")


@router.post("/generate", response_model=OntologyResponse)
async def generate_ontology(request: SchemaRequest):
    """
    Generate an RDF/TTL ontology from the provided JSON schema (request body).
    
    The schema should contain:
    - domain: The domain name for the ontology
    - schemas: List of table schemas with columns
    - user_email: Optional email of the user generating the ontology
    """
    try:
        # Convert Pydantic model to dict for processing
        schema_data = request.model_dump(by_alias=True)
        
        # Generate the ontology
        output_path = generate_ontology_from_schema(schema_data, output_dir=ASSETS_DIR)
        
        # Calculate stats
        table_count = len(request.schemas)
        column_count = sum(len(schema.columns) for schema in request.schemas)
        
        return OntologyResponse(
            message="Ontology generated successfully",
            output_path=output_path,
            domain=request.domain,
            table_count=table_count,
            column_count=column_count,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate ontology: {str(e)}")


@router.post("/generate/upload", response_model=OntologyResponse)
async def generate_ontology_from_file(
    file: UploadFile = File(..., description="JSON schema file"),
):
    """
    Generate an RDF/TTL ontology from an uploaded JSON schema file.
    
    The JSON file should contain:
    - domain: The domain name for the ontology
    - schemas: List of table schemas with columns
    - user_email: Optional email of the user generating the ontology
    """
    # Validate file extension
    if not file.filename.endswith('.json'):
        raise HTTPException(
            status_code=400,
            detail=f"File '{file.filename}' is not a JSON file. Only .json files are accepted"
        )
    print("API called: /ontology/generate/upload")
    try:
        # Read and parse the uploaded JSON file
        content = await file.read()
        schema_data = json.loads(content.decode('utf-8'))
        
        # Validate required fields
        if "domain" not in schema_data:
            raise HTTPException(status_code=400, detail="Missing required field: 'domain'")
        if "schemas" not in schema_data:
            raise HTTPException(status_code=400, detail="Missing required field: 'schemas'")
        
        # Generate the ontology using shared service
        output_path = generate_ontology_from_schema(schema_data, output_dir=ASSETS_DIR)
        
        # Calculate stats
        schemas = schema_data.get("schemas", [])
        table_count = len(schemas)
        column_count = sum(len(schema.get("columns", [])) for schema in schemas)
        
        return OntologyResponse(
            message="Ontology generated successfully from uploaded file",
            output_path=output_path,
            domain=schema_data["domain"],
            table_count=table_count,
            column_count=column_count,
        )
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=f"Invalid JSON file: {str(e)}")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate ontology: {str(e)}")


@router.post("/stick")
async def stick_ontologies(files: List[UploadFile] = File(...)):
    """
    Combine multiple TTL files into a single unified ontology.
    
    - Accepts multiple .ttl files
    - Merges all triples into a single RDF graph
    - Returns the combined TTL content
    """
    if len(files) < 2:
        raise HTTPException(
            status_code=400,
            detail="At least 2 TTL files are required to combine"
        )
    
    # Validate file extensions
    for file in files:
        if not file.filename.endswith(('.ttl', '.turtle')):
            raise HTTPException(
                status_code=400,
                detail=f"File '{file.filename}' is not a TTL file. All files must have .ttl or .turtle extension"
            )
    
    try:
        # Read uploaded files into content list
        ttl_contents = []
        for file in files:
            content = await file.read()
            ttl_contents.append({
                "content": content.decode('utf-8'),
                "filename": file.filename
            })
        
        # Use shared service to combine
        result = combine_ttl_content(ttl_contents)
        
        return {
            "message": "Ontologies combined successfully",
            **result
        }
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to combine ontologies: {str(e)}"
        )


@router.post("/stick/download")
async def stick_ontologies_download(files: List[UploadFile] = File(...)):
    """
    Combine multiple TTL files and return as a downloadable file.
    """
    if len(files) < 2:
        raise HTTPException(
            status_code=400,
            detail="At least 2 TTL files are required to combine"
        )
    
    for file in files:
        if not file.filename.endswith(('.ttl', '.turtle')):
            raise HTTPException(
                status_code=400,
                detail=f"File '{file.filename}' is not a TTL file"
            )
    
    try:
        # Read uploaded files into content list
        ttl_contents = []
        for file in files:
            content = await file.read()
            ttl_contents.append({
                "content": content.decode('utf-8'),
                "filename": file.filename
            })
        
        # Use shared service to combine
        result = combine_ttl_content(ttl_contents)
        
        return Response(
            content=result["content"],
            media_type="text/turtle",
            headers={
                "Content-Disposition": "attachment; filename=combined_ontology.ttl"
            }
        )
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to combine ontologies: {str(e)}"
        )


@router.get("/gcs/list")
async def list_gcs_contents(prefix: Optional[str] = None):
    """
    List all files and folders in the GCS bucket as a tree structure.
    
    - prefix: Optional folder prefix to filter results
    """
    try:
        tree_structure = GCSClient.list_bucket_contents(prefix=prefix)
        return {
            "success": True,
            "data": tree_structure
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to list GCS bucket contents: {str(e)}"
        )

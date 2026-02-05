from fastapi import APIRouter, HTTPException, Query, UploadFile, File
from typing import Optional, List
from pydantic import BaseModel
import os

from models.graph import (
    NodeCreate, NodeUpdate, NodeResponse,
    RelationshipCreate, RelationshipUpdate, RelationshipResponse,
    CypherQuery, CypherResponse
)
from services.neo4j_client import (
    Neo4jClient,
    create_node, get_node, get_nodes_by_label, update_node, delete_node,
    create_relationship, get_relationship, get_node_relationships,
    update_relationship, delete_relationship,
    execute_cypher, clear_graph, import_ttl_to_graph
)
from services.gcs_client import GCSClient

router = APIRouter(prefix="/graph", tags=["Neo4j Graph"])


# Health check
@router.get("/health")
async def neo4j_health():
    """Check Neo4j database connectivity."""
    is_connected = Neo4jClient.verify_connectivity()
    if is_connected:
        return {"status": "healthy", "database": Neo4jClient.get_database()}
    raise HTTPException(status_code=503, detail="Neo4j database is not available")


# Node CRUD endpoints
@router.post("/nodes", response_model=NodeResponse, status_code=201)
async def create_node_endpoint(node: NodeCreate):
    """Create a new node with labels and properties."""
    try:
        result = create_node(node.labels, node.properties)
        if result:
            return result
        raise HTTPException(status_code=500, detail="Failed to create node")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/nodes/{node_id}", response_model=NodeResponse)
async def get_node_endpoint(node_id: str):
    """Get a node by its element ID."""
    result = get_node(node_id)
    if result:
        return result
    raise HTTPException(status_code=404, detail="Node not found")


@router.get("/nodes", response_model=list[NodeResponse])
async def get_nodes_endpoint(
    label: str = Query(..., description="Node label to filter by"),
    limit: int = Query(100, ge=1, le=1000),
    skip: int = Query(0, ge=0)
):
    """Get nodes by label with pagination."""
    try:
        return get_nodes_by_label(label, limit=limit, skip=skip)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/nodes/{node_id}", response_model=NodeResponse)
async def update_node_endpoint(node_id: str, node: NodeUpdate):
    """Update a node's properties."""
    result = update_node(node_id, node.properties)
    if result:
        return result
    raise HTTPException(status_code=404, detail="Node not found")


@router.delete("/nodes/{node_id}", status_code=204)
async def delete_node_endpoint(node_id: str):
    """Delete a node and its relationships."""
    deleted = delete_node(node_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Node not found")


# Relationship CRUD endpoints
@router.post("/relationships", response_model=RelationshipResponse, status_code=201)
async def create_relationship_endpoint(rel: RelationshipCreate):
    """Create a relationship between two nodes."""
    try:
        result = create_relationship(
            rel.start_node_id,
            rel.end_node_id,
            rel.type,
            rel.properties
        )
        if result:
            return result
        raise HTTPException(
            status_code=404,
            detail="One or both nodes not found"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/relationships/{rel_id}", response_model=RelationshipResponse)
async def get_relationship_endpoint(rel_id: str):
    """Get a relationship by its element ID."""
    result = get_relationship(rel_id)
    if result:
        return result
    raise HTTPException(status_code=404, detail="Relationship not found")


@router.get("/nodes/{node_id}/relationships", response_model=list[RelationshipResponse])
async def get_node_relationships_endpoint(
    node_id: str,
    direction: str = Query("both", regex="^(incoming|outgoing|both)$"),
    type: Optional[str] = Query(None, description="Filter by relationship type")
):
    """Get relationships for a specific node."""
    try:
        return get_node_relationships(node_id, direction=direction, relationship_type=type)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/relationships/{rel_id}", response_model=RelationshipResponse)
async def update_relationship_endpoint(rel_id: str, rel: RelationshipUpdate):
    """Update a relationship's properties."""
    result = update_relationship(rel_id, rel.properties)
    if result:
        return result
    raise HTTPException(status_code=404, detail="Relationship not found")


@router.delete("/relationships/{rel_id}", status_code=204)
async def delete_relationship_endpoint(rel_id: str):
    """Delete a relationship."""
    deleted = delete_relationship(rel_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Relationship not found")


# Custom Cypher query endpoint
@router.post("/query", response_model=CypherResponse)
async def execute_query_endpoint(query: CypherQuery):
    """Execute a custom Cypher query."""
    try:
        results = execute_cypher(query.query, query.parameters)
        # Convert Neo4j types to serializable format
        serializable_results = []
        for record in results:
            serialized = {}
            for key, value in record.items():
                if hasattr(value, '__iter__') and not isinstance(value, (str, dict)):
                    # Handle Node, Relationship objects
                    if hasattr(value, 'labels'):
                        serialized[key] = {
                            "labels": list(value.labels),
                            "properties": dict(value)
                        }
                    elif hasattr(value, 'type'):
                        serialized[key] = {
                            "type": value.type,
                            "properties": dict(value)
                        }
                    else:
                        serialized[key] = list(value)
                else:
                    serialized[key] = value
            serializable_results.append(serialized)
        
        return CypherResponse(results=serializable_results, count=len(serializable_results))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Query execution failed: {str(e)}")


# Graph management endpoints
@router.post("/import/ttl")
async def import_ttl_endpoint(file: UploadFile = File(...)):
    """
    Upload and import a TTL (Turtle) file into Neo4j.
    
    - URIs become Resource nodes with appropriate labels from rdf:type
    - Literal values become node properties
    - Object properties become relationships
    """
    if not file.filename.endswith(('.ttl', '.turtle')):
        raise HTTPException(
            status_code=400,
            detail="File must be a TTL (Turtle) file with .ttl or .turtle extension"
        )
    
    try:
        content = await file.read()
        ttl_content = content.decode('utf-8')
        
        result = import_ttl_to_graph(ttl_content)
        
        return {
            "message": "TTL file imported successfully",
            "filename": file.filename,
            **result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to import TTL: {str(e)}")


class GCSFileImport(BaseModel):
    gcs_path: str


@router.post("/import/gcs")
async def import_gcs_ttl_endpoint(request: GCSFileImport):
    """
    Download a TTL file from GCS and import it into Neo4j.
    
    - gcs_path: The GCS path to the TTL file (e.g., "gs://bucket/path/file.ttl" or "bucket/path/file.ttl")
    """
    try:
        import logging
        logger = logging.getLogger(__name__)
        logger.info(f"Attempting to import GCS file: {request.gcs_path}")
        
        # Download file from GCS
        try:
            ttl_content = GCSClient.download_ttl(request.gcs_path)
            logger.info(f"Successfully downloaded {len(ttl_content)} bytes from GCS")
        except FileNotFoundError as e:
            raise HTTPException(status_code=404, detail=f"File not found in GCS: {str(e)}")
        except Exception as e:
            logger.error(f"GCS download error: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Failed to download from GCS: {str(e)}")
        
        # Import to Neo4j
        try:
            result = import_ttl_to_graph(ttl_content)
            logger.info(f"Successfully imported to Neo4j: {result}")
        except Exception as e:
            logger.error(f"Neo4j import error: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Failed to import to Neo4j: {str(e)}")
        
        return {
            "message": "GCS TTL file imported successfully to Neo4j",
            "gcs_path": request.gcs_path,
            **result
        }
    except HTTPException:
        raise
    except Exception as e:
        import logging
        logger = logging.getLogger(__name__)
        logger.error(f"Unexpected error importing GCS file: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to import GCS file: {str(e)}"
        )


@router.delete("/clear", status_code=200)
async def clear_graph_endpoint():
    """
    Delete ALL nodes and relationships from the graph.
    
    WARNING: This operation is irreversible and will remove all data.
    """
    try:
        result = clear_graph()
        return {
            "message": "Graph cleared successfully",
            **result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to clear graph: {str(e)}")


# D3 Visualization endpoint
@router.get("/d3-data")
async def get_d3_visualization_data(
    limit: Optional[int] = Query(None, description="Maximum number of nodes to return"),
    node_types: Optional[str] = Query(None, description="Comma-separated list of node types to filter")
):
    """
    Get graph data formatted for D3.js visualization.
    
    Returns nodes and links (edges) in D3-compatible format.
    Supports filtering by node types and limiting number of nodes.
    """
    try:
        # Build Cypher query based on filters
        node_types_list = [t.strip() for t in node_types.split(',')] if node_types else None
        
        # Base query to get all nodes
        if node_types_list:
            # Filter by types property (not Neo4j labels, since we store types as property)
            # Check if any of the requested types is in the node's types array
            type_conditions = " OR ".join([f"'{label}' IN n.types" for label in node_types_list])
            nodes_query = f"""
                MATCH (n:Resource)
                WHERE {type_conditions}
                RETURN 
                    elementId(n) as id,
                    labels(n) as labels,
                    properties(n) as props
                {f"LIMIT {limit}" if limit else ""}
            """
        else:
            nodes_query = f"""
                MATCH (n:Resource)
                RETURN 
                    elementId(n) as id,
                    labels(n) as labels,
                    properties(n) as props
                {f"LIMIT {limit}" if limit else ""}
            """
        
        # Execute node query
        node_records = execute_cypher(nodes_query)
        
        # Build node list for D3
        nodes = []
        node_ids = set()
        
        for record in node_records:
            node_id = record['id']
            node_ids.add(node_id)
            labels = record['labels']
            props = record['props']
            
            # Get types from properties (stored as array during import)
            types_list = props.get('types', [])
            
            # Determine primary type from types property, not Neo4j labels
            if types_list and len(types_list) > 0:
                primary_label = types_list[0]
            else:
                # Fallback to Neo4j labels if types property is missing
                primary_label = labels[0] if labels else 'Unknown'
            
            # Get node label from properties or URI
            node_label = props.get('label', props.get('rdfs_label', props.get('uri', node_id)))
            
            # Extract URI
            uri = props.get('uri', node_id)
            
            node_data = {
                'id': node_id,
                'label': node_label,
                'uri': uri,
                'type': primary_label,
                'types': types_list,  # Include full types array for frontend
                'group': primary_label,  # For D3 grouping
                'source': props.get('source', ''),
                'isBusiness': props.get('isBusiness', False),
                'isGlue': props.get('isGlue', False),
                'layer': props.get('layer', ''),
                'instanceType': props.get('instanceType', '')
            }
            nodes.append(node_data)
        
        # Get relationships between these nodes
        if node_ids:
            # Use elementId list for relationship query
            links_query = """
                MATCH (source)-[r]->(target)
                WHERE elementId(source) IN $node_ids AND elementId(target) IN $node_ids
                RETURN 
                    elementId(source) as source,
                    elementId(target) as target,
                    type(r) as type,
                    properties(r) as props
            """
            
            link_records = execute_cypher(links_query, {'node_ids': list(node_ids)})
            
            links = []
            for record in link_records:
                props = record['props']
                link_data = {
                    'source': record['source'],
                    'target': record['target'],
                    'type': record['type'],
                    'rel_source': props.get('source', ''),
                    'isBusiness': props.get('isBusiness', False),
                    'isGlue': props.get('isGlue', False),
                    'layer': props.get('layer', ''),
                    'predicate': props.get('predicate', record['type'])
                }
                links.append(link_data)
        else:
            links = []
        
        # Metadata
        metadata = {
            'node_count': len(nodes),
            'link_count': len(links),
            'limit': limit if limit else -1,
            'filters': node_types_list if node_types_list else [],
            'note': f"Showing {len(nodes)} nodes and {len(links)} relationships"
        }
        
        return {
            'nodes': nodes,
            'links': links,
            'metadata': metadata
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to fetch visualization data: {str(e)}"
        )


# NLP Query Model
class NLPQueryRequest(BaseModel):
    question: str


@router.post("/nlp-query")
async def nlp_query_endpoint(request: NLPQueryRequest):
    """
    Natural Language Query to Neo4j
    1. Converts Question -> Cypher (via Gemini)
    2. Runs Cypher -> Neo4j
    3. Converts Results -> English Answer (via Gemini)
    
    Uses NLP helper and Neo4j connection from services folder
    """
    try:
        # Import NLP helper from services folder
        from services.nlp_helper import NLPQueryHelper
        from services.neo4j_nlp_connection import Neo4jConnection
        
        if not request.question.strip():
            raise HTTPException(status_code=400, detail="Question cannot be empty")
        
        # Get Neo4j connection details from environment
        neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        neo4j_user = os.getenv("NEO4J_USER", "neo4j")
        neo4j_password = os.getenv("NEO4J_PASSWORD", "password")
        neo4j_database = os.getenv("NEO4J_DATABASE", "neo4j")
        
        # Create Neo4j connection
        neo4j_conn = Neo4jConnection(neo4j_uri, neo4j_user, neo4j_password, neo4j_database)
        
        if not neo4j_conn.verify_connectivity():
            raise HTTPException(status_code=503, detail="Neo4j database is not available")
        
        # Create NLP helper
        nlp_helper = NLPQueryHelper(neo4j_conn)
        
        # Execute the full NLP pipeline
        result = nlp_helper.query(request.question)
        
        # Close connection
        neo4j_conn.close()
        
        if result.get("status") == "error":
            raise HTTPException(status_code=500, detail=result.get("answer"))

        return {
            "status": "success",
            "answer": result["answer"],
            "cypher_query": result["cypher_query"],
            "data_preview": result["results"],
            "count": result["result_count"]
        }
    
    except HTTPException:
        raise
    except Exception as e:
        import logging
        logger = logging.getLogger(__name__)
        logger.error(f"NLP query error: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/clear-database")
async def clear_database(confirm: bool = Query(False, description="Must be true to confirm database clearing")):
    """
    Clear all data from the Neo4j database
    WARNING: This action cannot be undone!
    """
    if not confirm:
        raise HTTPException(
            status_code=400, 
            detail="Confirm parameter must be set to true to clear the database"
        )
    
    try:
        clear_graph()
        return {
            "status": "success",
            "message": "Database cleared successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to clear database: {str(e)}")

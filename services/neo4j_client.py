from neo4j import GraphDatabase
from contextlib import contextmanager
import os


class Neo4jClient:
    """Neo4j database client with connection management."""
    
    _driver = None
    
    @classmethod
    def get_driver(cls):
        """Get or create the Neo4j driver instance."""
        if cls._driver is None:
            uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
            user = os.getenv("NEO4J_USER", "neo4j")
            password = os.getenv("NEO4J_PASSWORD", "password")
            database = os.getenv("NEO4J_DATABASE", "neo4j")
            
            cls._driver = GraphDatabase.driver(uri, auth=(user, password))
            cls._database = database
        return cls._driver
    
    @classmethod
    def get_database(cls) -> str:
        """Get the configured database name."""
        return getattr(cls, '_database', os.getenv("NEO4J_DATABASE", "neo4j"))
    
    @classmethod
    def close(cls):
        """Close the driver connection."""
        if cls._driver is not None:
            cls._driver.close()
            cls._driver = None
    
    @classmethod
    @contextmanager
    def get_session(cls):
        """Get a database session context manager."""
        driver = cls.get_driver()
        session = driver.session(database=cls.get_database())
        try:
            yield session
        finally:
            session.close()
    
    @classmethod
    def verify_connectivity(cls) -> bool:
        """Verify database connectivity."""
        try:
            driver = cls.get_driver()
            driver.verify_connectivity()
            return True
        except Exception:
            return False


# CRUD Operations

def create_node(labels: list[str], properties: dict) -> dict:
    """Create a node with given labels and properties."""
    label_str = ":".join(labels) if labels else "Node"
    
    with Neo4jClient.get_session() as session:
        result = session.run(
            f"CREATE (n:{label_str} $props) RETURN n, elementId(n) as id",
            props=properties
        )
        record = result.single()
        if record:
            node = record["n"]
            return {
                "id": record["id"],
                "labels": list(node.labels),
                "properties": dict(node)
            }
        return None


def get_node(node_id: str) -> dict | None:
    """Get a node by its element ID."""
    with Neo4jClient.get_session() as session:
        result = session.run(
            "MATCH (n) WHERE elementId(n) = $id RETURN n, elementId(n) as id",
            id=node_id
        )
        record = result.single()
        if record:
            node = record["n"]
            return {
                "id": record["id"],
                "labels": list(node.labels),
                "properties": dict(node)
            }
        return None


def get_nodes_by_label(label: str, limit: int = 100, skip: int = 0) -> list[dict]:
    """Get nodes by label with pagination."""
    with Neo4jClient.get_session() as session:
        result = session.run(
            f"MATCH (n:{label}) RETURN n, elementId(n) as id SKIP $skip LIMIT $limit",
            skip=skip,
            limit=limit
        )
        nodes = []
        for record in result:
            node = record["n"]
            nodes.append({
                "id": record["id"],
                "labels": list(node.labels),
                "properties": dict(node)
            })
        return nodes


def update_node(node_id: str, properties: dict) -> dict | None:
    """Update a node's properties."""
    with Neo4jClient.get_session() as session:
        result = session.run(
            "MATCH (n) WHERE elementId(n) = $id SET n += $props RETURN n, elementId(n) as id",
            id=node_id,
            props=properties
        )
        record = result.single()
        if record:
            node = record["n"]
            return {
                "id": record["id"],
                "labels": list(node.labels),
                "properties": dict(node)
            }
        return None


def delete_node(node_id: str) -> bool:
    """Delete a node by its element ID."""
    with Neo4jClient.get_session() as session:
        result = session.run(
            "MATCH (n) WHERE elementId(n) = $id DETACH DELETE n RETURN count(n) as deleted",
            id=node_id
        )
        record = result.single()
        return record["deleted"] > 0 if record else False


def create_relationship(
    start_node_id: str,
    end_node_id: str,
    relationship_type: str,
    properties: dict | None = None
) -> dict | None:
    """Create a relationship between two nodes."""
    props = properties or {}
    
    with Neo4jClient.get_session() as session:
        result = session.run(
            f"""
            MATCH (a), (b)
            WHERE elementId(a) = $start_id AND elementId(b) = $end_id
            CREATE (a)-[r:{relationship_type} $props]->(b)
            RETURN r, elementId(r) as id, elementId(a) as start_id, elementId(b) as end_id
            """,
            start_id=start_node_id,
            end_id=end_node_id,
            props=props
        )
        record = result.single()
        if record:
            rel = record["r"]
            return {
                "id": record["id"],
                "type": rel.type,
                "start_node_id": record["start_id"],
                "end_node_id": record["end_id"],
                "properties": dict(rel)
            }
        return None


def get_relationship(rel_id: str) -> dict | None:
    """Get a relationship by its element ID."""
    with Neo4jClient.get_session() as session:
        result = session.run(
            """
            MATCH ()-[r]->()
            WHERE elementId(r) = $id
            RETURN r, elementId(r) as id, 
                   elementId(startNode(r)) as start_id, 
                   elementId(endNode(r)) as end_id
            """,
            id=rel_id
        )
        record = result.single()
        if record:
            rel = record["r"]
            return {
                "id": record["id"],
                "type": rel.type,
                "start_node_id": record["start_id"],
                "end_node_id": record["end_id"],
                "properties": dict(rel)
            }
        return None


def get_node_relationships(
    node_id: str,
    direction: str = "both",
    relationship_type: str | None = None
) -> list[dict]:
    """Get relationships for a node."""
    rel_pattern = f":{relationship_type}" if relationship_type else ""
    
    if direction == "outgoing":
        pattern = f"-[r{rel_pattern}]->"
    elif direction == "incoming":
        pattern = f"<-[r{rel_pattern}]-"
    else:
        pattern = f"-[r{rel_pattern}]-"
    
    with Neo4jClient.get_session() as session:
        result = session.run(
            f"""
            MATCH (n){pattern}(m)
            WHERE elementId(n) = $id
            RETURN r, elementId(r) as rel_id,
                   elementId(startNode(r)) as start_id,
                   elementId(endNode(r)) as end_id
            """,
            id=node_id
        )
        relationships = []
        for record in result:
            rel = record["r"]
            relationships.append({
                "id": record["rel_id"],
                "type": rel.type,
                "start_node_id": record["start_id"],
                "end_node_id": record["end_id"],
                "properties": dict(rel)
            })
        return relationships


def update_relationship(rel_id: str, properties: dict) -> dict | None:
    """Update a relationship's properties."""
    with Neo4jClient.get_session() as session:
        result = session.run(
            """
            MATCH ()-[r]->()
            WHERE elementId(r) = $id
            SET r += $props
            RETURN r, elementId(r) as id,
                   elementId(startNode(r)) as start_id,
                   elementId(endNode(r)) as end_id
            """,
            id=rel_id,
            props=properties
        )
        record = result.single()
        if record:
            rel = record["r"]
            return {
                "id": record["id"],
                "type": rel.type,
                "start_node_id": record["start_id"],
                "end_node_id": record["end_id"],
                "properties": dict(rel)
            }
        return None


def delete_relationship(rel_id: str) -> bool:
    """Delete a relationship by its element ID."""
    with Neo4jClient.get_session() as session:
        result = session.run(
            "MATCH ()-[r]->() WHERE elementId(r) = $id DELETE r RETURN count(r) as deleted",
            id=rel_id
        )
        record = result.single()
        return record["deleted"] > 0 if record else False


def execute_cypher(query: str, parameters: dict | None = None) -> list[dict]:
    """Execute a custom Cypher query."""
    with Neo4jClient.get_session() as session:
        result = session.run(query, parameters or {})
        return [dict(record) for record in result]


def clear_graph() -> dict:
    """Delete all nodes and relationships from the graph."""
    with Neo4jClient.get_session() as session:
        # Get counts before deletion
        count_result = session.run(
            "MATCH (n) OPTIONAL MATCH ()-[r]->() "
            "RETURN count(DISTINCT n) as nodes, count(DISTINCT r) as relationships"
        )
        counts = count_result.single()
        node_count = counts["nodes"] if counts else 0
        rel_count = counts["relationships"] if counts else 0
        
        # Delete all nodes and relationships
        session.run("MATCH (n) DETACH DELETE n")
        
        return {
            "deleted_nodes": node_count,
            "deleted_relationships": rel_count
        }


def import_ttl_to_graph(ttl_content: str) -> dict:
    """
    Import RDF/TTL content into Neo4j as nodes and relationships.
    
    - Each unique subject/object URI becomes a Resource node
    - Literals become properties on the subject node
    - Object properties become relationships between nodes
    """
    from rdflib import Graph, Literal, URIRef, BNode
    from rdflib.namespace import RDF, RDFS, OWL
    import re
    
    g = Graph()
    g.parse(data=ttl_content, format="turtle")
    
    nodes_created = 0
    relationships_created = 0
    properties_set = 0
    
    def uri_to_label(uri: str) -> str:
        """Extract a readable label from URI."""
        if "#" in uri:
            return uri.split("#")[-1]
        return uri.rstrip("/").split("/")[-1]
    
    def sanitize_rel_type(name: str) -> str:
        """Convert property name to valid Neo4j relationship type."""
        # Remove invalid characters and convert to UPPER_SNAKE_CASE
        name = re.sub(r'[^a-zA-Z0-9_]', '_', name)
        return name.upper()
    
    def detect_item_type(uri_str: str) -> tuple[bool, bool, str]:
        """
        Detect if a URI represents a business item, glue item, or technical item.
        
        Args:
            uri_str: The URI string to analyze
            
        Returns:
            tuple: (is_business, is_glue, layer)
                - is_business: True if it's a business concept
                - is_glue: True if it's a glue item
                - layer: "Business", "Glue", or "Technical"
        
        Business Layer Patterns (STRICT):
            - 'business' (in URI path/namespace)
            - 'ford_biz' (in URI)
            - 'business_semantics' (in URI)
        
        Glue Layer Patterns (STRICT):
            - 'ford_glue' (in URI)
            - 'glue' (in URI path/namespace)
        """
        # STRICT: Check for business namespace patterns ONLY
        is_business = (
            'business' in uri_str or 
            'ford_biz' in uri_str or
            'business_semantics' in uri_str
        )
        
        # STRICT: Check for glue namespace patterns ONLY
        is_glue = (
            'ford_glue' in uri_str or
            'glue' in uri_str
        )
        
        # Determine layer
        if is_business:
            layer = "Business"
        elif is_glue:
            layer = "Glue"
        else:
            layer = "Technical"
        
        return is_business, is_glue, layer
    
    def get_node_labels(subject_uri: str) -> list[str]:
        """Get RDF types for a subject as Neo4j labels."""
        labels = ["Resource"]
        for _, _, obj in g.triples((URIRef(subject_uri), RDF.type, None)):
            if isinstance(obj, URIRef):
                type_label = uri_to_label(str(obj))
                if type_label and type_label not in labels:
                    labels.append(type_label)
        return labels
    
    with Neo4jClient.get_session() as session:
        # First pass: Create all unique subject/object nodes IN BATCH
        uri_to_node_id = {}
        
        subjects = set()
        for s, p, o in g:
            if isinstance(s, (URIRef, BNode)):
                subjects.add(str(s))
            if isinstance(o, URIRef) and p != RDF.type:
                subjects.add(str(o))
        
        # Batch node creation - much faster!
        batch_size = 500
        subject_list = list(subjects)
        
        for i in range(0, len(subject_list), batch_size):
            batch = subject_list[i:i + batch_size]
            node_data = []
            
            for uri in batch:
                labels = get_node_labels(uri)
                # Use only Resource label for MERGE, add others as property
                is_business, is_glue, layer = detect_item_type(uri)
                
                node_data.append({
                    'uri': uri,
                    'name': uri_to_label(uri),
                    'types': labels[1:] if len(labels) > 1 else [],  # Exclude Resource
                    'is_business': is_business,
                    'is_glue': is_glue,
                    'layer': layer
                })
            
            # Batch create nodes
            result = session.run("""
                UNWIND $nodes as node
                MERGE (n:Resource {uri: node.uri})
                ON CREATE SET 
                    n.name = node.name,
                    n.types = node.types,
                    n.isBusiness = node.is_business,
                    n.isGlue = node.is_glue,
                    n.layer = node.layer
                ON MATCH SET
                    n.isBusiness = coalesce(n.isBusiness, false) OR node.is_business,
                    n.isGlue = coalesce(n.isGlue, false) OR node.is_glue
                RETURN elementId(n) as id, n.uri as uri
            """, nodes=node_data)
            
            for record in result:
                uri_to_node_id[record["uri"]] = record["id"]
                nodes_created += 1
        
        # Second pass: Collect all properties efficiently
        property_updates = []
        for s, p, o in g:
            subject_uri = str(s)
            predicate_uri = str(p)
            
            if p == RDF.type:
                continue
            
            prop_name = uri_to_label(predicate_uri)
            
            if isinstance(o, Literal):
                if subject_uri in uri_to_node_id:
                    safe_prop = re.sub(r'[^a-zA-Z0-9_]', '_', prop_name)
                    
                    property_updates.append({
                        'id': uri_to_node_id[subject_uri],
                        'props': {safe_prop: str(o)}
                    })
        
        # Group properties by node ID for batch update
        if property_updates:
            props_by_node = {}
            for update in property_updates:
                node_id = update['id']
                if node_id not in props_by_node:
                    props_by_node[node_id] = {}
                props_by_node[node_id].update(update['props'])
            
            # Batch update all properties for each node in one query
            node_updates = [{'id': nid, 'props': props} for nid, props in props_by_node.items()]
            
            for i in range(0, len(node_updates), batch_size):
                batch = node_updates[i:i + batch_size]
                session.run("""
                    UNWIND $updates as update
                    MATCH (n) WHERE elementId(n) = update.id
                    SET n += update.props
                    RETURN count(n) as updated
                """, updates=batch)
                properties_set += sum(len(u['props']) for u in batch)
        
        # Third pass: Batch create relationships
        relationship_data = []
        for s, p, o in g:
            subject_uri = str(s)
            predicate_uri = str(p)
            
            if p == RDF.type:
                continue
            
            prop_name = uri_to_label(predicate_uri)
            
            if isinstance(o, URIRef):
                object_uri = str(o)
                if subject_uri in uri_to_node_id and object_uri in uri_to_node_id:
                    rel_type = sanitize_rel_type(prop_name)
                    
                    is_business_rel, is_glue_rel, layer_rel = detect_item_type(predicate_uri)
                    subj_is_business, subj_is_glue, _ = detect_item_type(subject_uri)
                    obj_is_business, obj_is_glue, _ = detect_item_type(object_uri)
                    
                    final_is_business = is_business_rel or subj_is_business or obj_is_business
                    final_is_glue = is_glue_rel or subj_is_glue or obj_is_glue
                    
                    if final_is_business:
                        final_layer = "Business"
                    elif final_is_glue:
                        final_layer = "Glue"
                    else:
                        final_layer = "Technical"
                    
                    relationship_data.append({
                        'start_id': uri_to_node_id[subject_uri],
                        'end_id': uri_to_node_id[object_uri],
                        'type': rel_type,
                        'predicate': predicate_uri,
                        'is_business': final_is_business,
                        'is_glue': final_is_glue,
                        'layer': final_layer
                    })
        
        # Batch create relationships - group by type for efficiency
        if relationship_data:
            rels_by_type = {}
            for rel in relationship_data:
                rel_type = rel['type']
                if rel_type not in rels_by_type:
                    rels_by_type[rel_type] = []
                rels_by_type[rel_type].append(rel)
            
            for rel_type, rels in rels_by_type.items():
                for i in range(0, len(rels), batch_size):
                    batch = rels[i:i + batch_size]
                    session.run(f"""
                        UNWIND $rels as rel
                        MATCH (a), (b)
                        WHERE elementId(a) = rel.start_id AND elementId(b) = rel.end_id
                        MERGE (a)-[r:{rel_type}]->(b)
                        SET r.predicate = rel.predicate,
                            r.isBusiness = rel.is_business,
                            r.isGlue = rel.is_glue,
                            r.layer = rel.layer
                        RETURN count(r) as created
                    """, rels=batch)
                    relationships_created += len(batch)
    
    return {
        "nodes_created": nodes_created,
        "relationships_created": relationships_created,
        "properties_set": properties_set,
        "total_triples": len(g)
    }

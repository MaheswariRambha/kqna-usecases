import os
import re
from datetime import datetime
from rdflib import Graph, Literal, Namespace, RDF, RDFS, OWL, XSD, URIRef

# Namespaces
DCTERMS = Namespace("http://purl.org/dc/terms/")
PROV = Namespace("http://www.w3.org/ns/prov#")
SKOS = Namespace("http://www.w3.org/2004/02/skos/core#")

# Mapping BigQuery types to XSD types
BQ_TO_XSD = {
    "string": XSD.string,
    "bytes": XSD.base64Binary,
    "integer": XSD.integer,
    "int64": XSD.integer,
    "float": XSD.float,
    "float64": XSD.double,
    "numeric": XSD.decimal,
    "bignumeric": XSD.decimal,
    "boolean": XSD.boolean,
    "bool": XSD.boolean,
    "timestamp": XSD.dateTime,
    "date": XSD.date,
    "time": XSD.time,
    "datetime": XSD.dateTime,
    "geography": XSD.string,
    "record": OWL.Thing,
}


def snake_to_camel(s: str) -> str:
    """Convert snake_case to camelCase."""
    # Remove leading underscores and special chars
    s = re.sub(r'^[_\-]+', '', s)
    parts = re.split(r'[_\-]+', s)
    if not parts:
        return s
    return parts[0].lower() + ''.join(p.title() for p in parts[1:])


def snake_to_pascal(s: str) -> str:
    """Convert snake_case to PascalCase."""
    s = re.sub(r'^[_\-]+', '', s)
    parts = re.split(r'[_\-]+', s)
    return ''.join(p.title() for p in parts if p)


def humanize(s: str) -> str:
    """Convert snake_case or kebab-case to human-readable title."""
    return re.sub(r'[_\-]+', ' ', s).strip().replace('  ', ' ').title()


def get_xsd_type(bq_type: str) -> URIRef:
    """Map BigQuery data type to XSD type."""
    return BQ_TO_XSD.get(bq_type.lower(), XSD.string)


def infer_type_from_name(column_name: str) -> URIRef:
    """Infer XSD type from column name patterns."""
    name_lower = column_name.lower()
    
    if any(suffix in name_lower for suffix in ['_dt', '_date', 'date']):
        return XSD.date
    elif any(suffix in name_lower for suffix in ['_datetime', 'datetime', '_timestamp']):
        return XSD.dateTime
    elif any(suffix in name_lower for suffix in ['_time']):
        return XSD.time
    elif any(suffix in name_lower for suffix in ['_nb', '_number', '_count', '_ct', '_id']):
        return XSD.integer
    elif any(suffix in name_lower for suffix in ['_am', '_amount', '_rate', '_rt', '_pc', '_percent']):
        return XSD.decimal
    elif any(suffix in name_lower for suffix in ['_indicator', '_flag', '_status']):
        return XSD.boolean
    else:
        return XSD.string


def generate_ontology_from_schema(schema_data: dict, output_dir: str = "assets/ontologies") -> str:
    """
    Generate an RDF/TTL ontology from schema data.
    
    Args:
        schema_data: Dictionary containing domain, schemas, and optional metadata
        output_dir: Directory to write the output TTL file
        
    Returns:
        Path to the generated TTL file
    """
    domain = schema_data.get("domain", "default_domain")
    schemas = schema_data.get("schemas", [])
    user_email = schema_data.get("user_email", "unknown@example.com")
    
    # Create domain-specific namespace
    domain_pascal = snake_to_pascal(domain)
    FORD = Namespace(f"http://ford.com/ontology/platform{domain}#")
    FORD_VOCAB = Namespace("http://ford.com/vocabulary#")
    FORD_COMMON = Namespace("http://ford.com/ontology/common#")
    
    # Initialize graph
    g = Graph()
    g.bind("ford", FORD)
    g.bind("ford-vocab", FORD_VOCAB)
    g.bind("ford-common", FORD_COMMON)
    g.bind("owl", OWL)
    g.bind("rdfs", RDFS)
    g.bind("xsd", XSD)
    g.bind("dcterms", DCTERMS)
    g.bind("prov", PROV)
    g.bind("skos", SKOS)
    
    # Ontology-level metadata
    ontology_uri = URIRef(f"http://ford.com/ontology/platform{domain}")
    g.add((ontology_uri, RDF.type, OWL.Ontology))
    g.add((ontology_uri, DCTERMS.creator, Literal("Ford Motor Company - Ontology Generator")))
    g.add((ontology_uri, DCTERMS.description, Literal(f"Auto-generated ontology for {humanize(domain)}", lang="en")))
    g.add((ontology_uri, DCTERMS.license, URIRef("https://ford.com/ontology/license")))
    g.add((ontology_uri, DCTERMS.publisher, Literal("Ford Motor Company")))
    g.add((ontology_uri, DCTERMS.title, Literal(f"{humanize(domain)} Ontology", lang="en")))
    g.add((ontology_uri, OWL.versionInfo, Literal("1.0.0")))
    g.add((ontology_uri, DCTERMS.created, Literal(datetime.utcnow().isoformat(), datatype=XSD.dateTime)))
    g.add((ontology_uri, PROV.wasGeneratedBy, Literal(user_email)))
    
    # Default metadata values
    default_business_owner = ["Ford Credit Product Management", "Product Management"]
    default_data_classification = ["Internal"]
    default_privacy_classification = ["PublicData"]
    default_technical_owner = ["Data Engineering Team"]
    
    # Process each schema (table)
    for schema in schemas:
        table_id = schema.get("table_id", "unknown_table")
        qualified_name = schema.get("name", "")
        dataset_id = schema.get("dataset_id", "")
        project_id = schema.get("project_id", "")
        columns = schema.get("columns", [])
        
        # Create class for the table
        class_name = snake_to_pascal(table_id)
        class_uri = FORD[class_name]
        g.add((class_uri, RDF.type, OWL.Class))
        g.add((class_uri, RDFS.label, Literal(humanize(table_id), lang="en")))
        g.add((class_uri, RDFS.comment, Literal(f"Class representing the {humanize(table_id)} table.", lang="en")))
        g.add((class_uri, FORD.qualifiedName, Literal(qualified_name)))
        g.add((class_uri, FORD.datasetId, Literal(dataset_id)))
        g.add((class_uri, FORD.projectId, Literal(project_id)))
        
        # Source system from dataset
        g.add((class_uri, FORD.sourceSystem, Literal(dataset_id, lang="en")))
        
        # Process columns
        for col in columns:
            col_name = col.get("name", "")
            if not col_name:
                continue
                
            # Handle nested column names (e.g., "accrual_type.za004_first_anniversary_dt")
            prop_name = snake_to_camel(col_name.replace(".", "_"))
            prop_uri = FORD[prop_name]
            
            # Get data type - infer from name if not provided
            data_type = col.get("data_type", col.get("dataType", ""))
            if data_type:
                xsd_type = get_xsd_type(data_type)
            else:
                xsd_type = infer_type_from_name(col_name)
            
            # Add property
            g.add((prop_uri, RDF.type, OWL.DatatypeProperty))
            g.add((prop_uri, RDFS.domain, class_uri))
            g.add((prop_uri, RDFS.range, xsd_type))
            g.add((prop_uri, RDFS.label, Literal(humanize(col_name), lang="en")))
            
            # Description from schema
            description = col.get("description", {})
            if isinstance(description, dict):
                desc_text = description.get("current") or description.get("generated") or ""
            else:
                desc_text = str(description) if description else ""
            
            if desc_text:
                g.add((prop_uri, RDFS.comment, Literal(desc_text, lang="en")))
            else:
                g.add((prop_uri, RDFS.comment, Literal(f"Column {col_name} from table {table_id}.", lang="en")))
            
            # Mapped from column
            mapped_from = f"{qualified_name}.{col_name}"
            g.add((prop_uri, FORD.mappedFromColumn, Literal(mapped_from, lang="en")))
            
            # SKOS definition
            g.add((prop_uri, SKOS.definition, Literal(f"{humanize(col_name)}.", lang="en")))
            
            # Add metadata annotations
            for owner in default_business_owner:
                g.add((prop_uri, FORD.businessOwner, Literal(owner, lang="en")))
            for dc in default_data_classification:
                g.add((prop_uri, FORD.dataClassification, Literal(dc, lang="en")))
            for pc in default_privacy_classification:
                g.add((prop_uri, FORD.privacyClassification, Literal(pc, lang="en")))
            for to in default_technical_owner:
                g.add((prop_uri, FORD.technicalOwner, Literal(to, lang="en")))
            g.add((prop_uri, FORD.sourceSystem, Literal(dataset_id, lang="en")))
    
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # Generate output filename
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    output_filename = f"{domain}_{timestamp}_data_rel.ttl"
    output_path = os.path.join(output_dir, output_filename)
    
    # Serialize and write
    with open(output_path, "w") as f:
        f.write(g.serialize(format="turtle"))
    
    return output_path

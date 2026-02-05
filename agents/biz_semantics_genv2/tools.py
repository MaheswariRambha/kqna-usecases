# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Tools for the Business Semantics Generator V2 Agent.

These tools handle:
- Loading and parsing TTL ontology files (data relationship ontology)
- Loading and parsing JSON information schemas
- Extracting business concepts, rules, and relationships
- Analyzing semantic meaning and purpose
"""

import json
import os
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

# Add project root to path for imports
import sys
_project_root = Path(__file__).parent.parent.parent
if str(_project_root) not in sys.path:
    sys.path.insert(0, str(_project_root))
from services.gcs_client import GCSClient

try:
    from rdflib import Graph, Namespace, URIRef, Literal, BNode
    from rdflib.namespace import RDF, RDFS, OWL, XSD, SKOS, DCTERMS
    RDFLIB_AVAILABLE = True
except ImportError:
    RDFLIB_AVAILABLE = False


# In-memory storage for loaded data
_loaded_data: dict = {
    "json_schema": None,
    "ttl_content": None,
    "namespaces": {},
    "entities": {},
    "domain": None,
    "classes": [],
    "datatype_properties": [],
    "object_properties": [],
    "all_columns": [],
}


def _get_ttl_graph() -> "Graph":
    """Get a fresh RDFlib Graph from stored TTL content."""
    if not RDFLIB_AVAILABLE:
        return None
    if not _loaded_data.get("ttl_content"):
        return None
    g = Graph()
    g.parse(data=_loaded_data["ttl_content"], format="turtle")
    return g

def get_results_directory() -> Path:
    """Get the results directory path, creating it if it doesn't exist.
    
    Uses ASSETS_DIR environment variable if set, otherwise defaults to assets/ontologies.
    """
    assets_dir = os.getenv("ASSETS_DIR")
    
    if assets_dir:
        results_dir = Path(assets_dir)
    else:
        # Navigate from tools.py -> biz_semantics_genv2 -> Agents -> project root
        module_dir = Path(__file__).parent
        project_root = module_dir.parent.parent
        results_dir = project_root / "assets" / "ontologies"
    
    results_dir.mkdir(parents=True, exist_ok=True)
    return results_dir

def _convert_table_name_to_class(table_id: str) -> str:
    """Convert a table_id to a PascalCase class name.
    
    Example: za001_retail_account_vw -> Za001RetailAccountVw
    """
    parts = table_id.split('_')
    return ''.join(part.capitalize() for part in parts)


def load_ttl_ontology(file_path: str) -> dict:
    """
    Load and parse a TTL (Turtle) ontology file representing the data relationship ontology.
    
    This tool loads the TTL file which contains the technical/data relationship layer
    that the business semantic layer builds upon.
    
    Args:
        file_path: Path to the TTL file (absolute or relative to workspace)
    
    Returns:
        dict: Summary of loaded ontology with classes, properties, and namespaces
    """
    if not RDFLIB_AVAILABLE:
        return {"error": "RDFlib is not installed. Please install it with: pip install rdflib"}
    
    # Handle relative paths
    if not os.path.isabs(file_path):
        workspace_root = Path(__file__).parent.parent
        file_path = workspace_root / file_path
    
    try:
        # Read the raw content
        with open(file_path, 'r', encoding='utf-8') as f:
            ttl_content = f.read()
        
        # Store the content
        _loaded_data["ttl_content"] = ttl_content
        
        # Parse with RDFlib
        g = Graph()
        g.parse(data=ttl_content, format="turtle")
        
        # Extract namespaces
        namespaces = {}
        for prefix, namespace in g.namespaces():
            namespaces[prefix] = str(namespace)
        _loaded_data["namespaces"] = namespaces
        
        # Extract classes
        classes = []
        for s in g.subjects(RDF.type, OWL.Class):
            class_name = str(s).split('#')[-1] if '#' in str(s) else str(s).split('/')[-1]
            label = g.value(s, RDFS.label)
            comment = g.value(s, RDFS.comment)
            definition = g.value(s, SKOS.definition)
            classes.append({
                "uri": str(s),
                "name": class_name,
                "label": str(label) if label else None,
                "comment": str(comment) if comment else None,
                "definition": str(definition) if definition else None,
            })
        _loaded_data["classes"] = classes
        
        # Extract datatype properties
        datatype_properties = []
        for s in g.subjects(RDF.type, OWL.DatatypeProperty):
            prop_name = str(s).split('#')[-1] if '#' in str(s) else str(s).split('/')[-1]
            label = g.value(s, RDFS.label)
            domain = g.value(s, RDFS.domain)
            range_val = g.value(s, RDFS.range)
            comment = g.value(s, RDFS.comment)
            definition = g.value(s, SKOS.definition)
            datatype_properties.append({
                "uri": str(s),
                "name": prop_name,
                "label": str(label) if label else None,
                "domain": str(domain) if domain else None,
                "range": str(range_val) if range_val else None,
                "comment": str(comment) if comment else None,
                "definition": str(definition) if definition else None,
            })
        _loaded_data["datatype_properties"] = datatype_properties
        
        # Extract object properties
        object_properties = []
        for s in g.subjects(RDF.type, OWL.ObjectProperty):
            prop_name = str(s).split('#')[-1] if '#' in str(s) else str(s).split('/')[-1]
            label = g.value(s, RDFS.label)
            domain = g.value(s, RDFS.domain)
            range_val = g.value(s, RDFS.range)
            comment = g.value(s, RDFS.comment)
            definition = g.value(s, SKOS.definition)
            object_properties.append({
                "uri": str(s),
                "name": prop_name,
                "label": str(label) if label else None,
                "domain": str(domain) if domain else None,
                "range": str(range_val) if range_val else None,
                "comment": str(comment) if comment else None,
                "definition": str(definition) if definition else None,
            })
        _loaded_data["object_properties"] = object_properties
        
        return {
            "status": "success",
            "file": str(file_path),
            "statistics": {
                "total_triples": len(g),
                "namespaces": len(namespaces),
                "classes": len(classes),
                "datatype_properties": len(datatype_properties),
                "object_properties": len(object_properties),
            },
            "namespaces": namespaces,
            "sample_classes": classes[:5] if len(classes) > 5 else classes,
            "sample_properties": datatype_properties[:5] if len(datatype_properties) > 5 else datatype_properties,
        }
    except FileNotFoundError:
        return {"error": f"File not found: {file_path}"}
    except Exception as e:
        return {"error": f"Failed to parse TTL file: {str(e)}"}


def load_json_schema(file_path: str) -> dict:
    """
    Load and parse a JSON information schema file.
    
    This tool loads the JSON schema containing data source definitions
    which provides context for understanding the business meaning of entities.
    
    Args:
        file_path: Path to the JSON file (absolute or relative to workspace)
    
    Returns:
        dict: Summary of loaded schema with entities and column information
    """
    # Handle relative paths
    if not os.path.isabs(file_path):
        workspace_root = Path(__file__).parent.parent
        file_path = workspace_root / file_path
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            schema_data = json.load(f)
        
        _loaded_data["json_schema"] = schema_data
        _loaded_data["domain"] = schema_data.get("domain", "unknown")
        
        # Extract entities from schemas
        entities = {}
        if "schemas" in schema_data:
            for schema in schema_data["schemas"]:
                table_id = schema.get("table_id", "unknown")
                class_name = _convert_table_name_to_class(table_id)
                
                columns = []
                for col in schema.get("columns", []):
                    col_name = col.get("name", "")
                    col_desc = col.get("description", {})
                    columns.append({
                        "name": col_name,
                        "description": col_desc.get("current") or col_desc.get("generated"),
                    })
                
                entities[class_name] = {
                    "table_id": table_id,
                    "dataset_id": schema.get("dataset_id"),
                    "project_id": schema.get("project_id"),
                    "full_name": schema.get("name"),
                    "columns": columns,
                    "column_count": len(columns),
                }
        
        _loaded_data["entities"] = entities
        
        # Get supplemental data if available
        supplemental = schema_data.get("supplemental_data", {})
        
        return {
            "status": "success",
            "file": str(file_path),
            "domain": _loaded_data["domain"],
            "statistics": {
                "total_entities": len(entities),
                "total_columns": sum(e["column_count"] for e in entities.values()),
            },
            "entity_names": list(entities.keys())[:20],
            "has_supplemental_data": bool(supplemental),
        }
    except FileNotFoundError:
        return {"error": f"File not found: {file_path}"}
    except json.JSONDecodeError as e:
        return {"error": f"Invalid JSON file: {str(e)}"}
    except Exception as e:
        return {"error": f"Failed to load JSON schema: {str(e)}"}


def parse_ttl_content(ttl_string: str) -> dict:
    """
    Parse TTL ontology content provided as a string.
    
    Use this when the user pastes TTL content directly rather than providing a file path.
    
    Args:
        ttl_string: The TTL content as a string
    
    Returns:
        dict: Summary of parsed ontology
    """
    if not RDFLIB_AVAILABLE:
        return {"error": "RDFlib is not installed. Please install it with: pip install rdflib"}
    
    try:
        _loaded_data["ttl_content"] = ttl_string
        
        g = Graph()
        g.parse(data=ttl_string, format="turtle")
        
        # Extract namespaces
        namespaces = {}
        for prefix, namespace in g.namespaces():
            namespaces[prefix] = str(namespace)
        _loaded_data["namespaces"] = namespaces
        
        # Extract classes
        classes = []
        for s in g.subjects(RDF.type, OWL.Class):
            class_name = str(s).split('#')[-1] if '#' in str(s) else str(s).split('/')[-1]
            classes.append({"uri": str(s), "name": class_name})
        _loaded_data["classes"] = classes
        
        # Extract properties
        datatype_properties = []
        for s in g.subjects(RDF.type, OWL.DatatypeProperty):
            prop_name = str(s).split('#')[-1] if '#' in str(s) else str(s).split('/')[-1]
            datatype_properties.append({"uri": str(s), "name": prop_name})
        _loaded_data["datatype_properties"] = datatype_properties
        
        object_properties = []
        for s in g.subjects(RDF.type, OWL.ObjectProperty):
            prop_name = str(s).split('#')[-1] if '#' in str(s) else str(s).split('/')[-1]
            object_properties.append({"uri": str(s), "name": prop_name})
        _loaded_data["object_properties"] = object_properties
        
        return {
            "status": "success",
            "source": "pasted content",
            "statistics": {
                "total_triples": len(g),
                "namespaces": len(namespaces),
                "classes": len(classes),
                "datatype_properties": len(datatype_properties),
                "object_properties": len(object_properties),
            },
        }
    except Exception as e:
        return {"error": f"Failed to parse TTL content: {str(e)}"}


def parse_json_schema_content(json_string: str) -> dict:
    """
    Parse JSON information schema provided as a string.
    
    Use this when the user pastes JSON content directly rather than providing a file path.
    
    Args:
        json_string: The JSON content as a string
    
    Returns:
        dict: Summary of parsed schema
    """
    try:
        schema_data = json.loads(json_string)
        _loaded_data["json_schema"] = schema_data
        _loaded_data["domain"] = schema_data.get("domain", "unknown")
        
        # Extract entities
        entities = {}
        if "schemas" in schema_data:
            for schema in schema_data["schemas"]:
                table_id = schema.get("table_id", "unknown")
                class_name = _convert_table_name_to_class(table_id)
                entities[class_name] = {
                    "table_id": table_id,
                    "columns": [c.get("name") for c in schema.get("columns", [])],
                    "column_count": len(schema.get("columns", [])),
                }
        
        _loaded_data["entities"] = entities
        
        return {
            "status": "success",
            "source": "pasted content",
            "domain": _loaded_data["domain"],
            "entity_count": len(entities),
            "entity_names": list(entities.keys())[:20],
        }
    except json.JSONDecodeError as e:
        return {"error": f"Invalid JSON content: {str(e)}"}
    except Exception as e:
        return {"error": f"Failed to parse JSON content: {str(e)}"}


def get_all_classes() -> dict:
    """
    Get all classes (entities) from the loaded ontology.
    
    Returns a list of all OWL classes which represent business entities/concepts
    in the data relationship ontology.
    
    Returns:
        dict: List of all classes with their metadata
    """
    classes = _loaded_data.get("classes", [])
    if not classes:
        return {"error": "No ontology loaded. Use load_ttl_ontology first."}
    
    return {
        "total_classes": len(classes),
        "classes": classes,
    }


def get_all_properties() -> dict:
    """
    Get all properties from the loaded ontology.
    
    Returns both datatype properties (attributes) and object properties (relationships).
    
    Returns:
        dict: Dictionary with datatype_properties and object_properties
    """
    datatype_props = _loaded_data.get("datatype_properties", [])
    object_props = _loaded_data.get("object_properties", [])
    
    if not datatype_props and not object_props:
        return {"error": "No ontology loaded. Use load_ttl_ontology first."}
    
    return {
        "datatype_properties": {
            "count": len(datatype_props),
            "properties": datatype_props,
        },
        "object_properties": {
            "count": len(object_props),
            "properties": object_props,
        },
    }


def get_ontology_namespaces() -> dict:
    """
    Get all namespaces defined in the loaded ontology.
    
    Namespaces are important for understanding the context and origin
    of concepts in the ontology.
    
    Returns:
        dict: Dictionary of prefix -> namespace URI mappings
    """
    namespaces = _loaded_data.get("namespaces", {})
    if not namespaces:
        return {"error": "No ontology loaded. Use load_ttl_ontology first."}
    
    return {
        "namespace_count": len(namespaces),
        "namespaces": namespaces,
    }


def get_class_details(class_name: str) -> dict:
    """
    Get detailed information about a specific class.
    
    Retrieves all properties (attributes and relationships) associated with the class,
    as well as any metadata like labels, comments, and definitions.
    
    Args:
        class_name: The name of the class to look up (e.g., "Za001RetailAccountVw")
    
    Returns:
        dict: Detailed information about the class including all its properties
    """
    classes = _loaded_data.get("classes", [])
    datatype_props = _loaded_data.get("datatype_properties", [])
    object_props = _loaded_data.get("object_properties", [])
    
    # Find the class
    class_info = None
    for c in classes:
        if c["name"].lower() == class_name.lower():
            class_info = c
            break
    
    if not class_info:
        return {"error": f"Class '{class_name}' not found in loaded ontology."}
    
    # Find properties with this class as domain
    class_uri = class_info["uri"]
    
    attributes = []
    for prop in datatype_props:
        if prop.get("domain") and class_name.lower() in prop["domain"].lower():
            attributes.append(prop)
    
    relationships = []
    for prop in object_props:
        if prop.get("domain") and class_name.lower() in prop["domain"].lower():
            relationships.append(prop)
    
    # Also check JSON schema for additional column info
    entity_info = _loaded_data.get("entities", {}).get(class_name)
    
    return {
        "class": class_info,
        "attributes": {
            "count": len(attributes),
            "list": attributes,
        },
        "relationships": {
            "count": len(relationships),
            "list": relationships,
        },
        "json_schema_info": entity_info,
    }


def get_entities_by_domain() -> dict:
    """
    Group entities/classes by their inferred business domain.
    
    Analyzes class names and properties to group entities into logical
    business domains like Customer, Account, Survey, etc.
    
    Returns:
        dict: Entities grouped by inferred business domain
    """
    classes = _loaded_data.get("classes", [])
    if not classes:
        return {"error": "No ontology loaded. Use load_ttl_ontology first."}
    
    # Infer domains from class names
    domains = defaultdict(list)
    
    domain_patterns = {
        "Customer": ["customer", "consumer", "user", "profile"],
        "Account": ["account", "retail", "za001", "zca001"],
        "Survey": ["survey", "nps", "journey", "feedback"],
        "Financial": ["payment", "fee", "accrual", "balance", "amount"],
        "Operations": ["call", "dealer", "center", "service"],
        "Reference": ["lookup", "master", "reference", "code"],
    }
    
    for cls in classes:
        class_name_lower = cls["name"].lower()
        assigned = False
        
        for domain, patterns in domain_patterns.items():
            if any(p in class_name_lower for p in patterns):
                domains[domain].append(cls["name"])
                assigned = True
                break
        
        if not assigned:
            domains["Other"].append(cls["name"])
    
    return {
        "domains": dict(domains),
        "domain_counts": {k: len(v) for k, v in domains.items()},
    }


def get_business_concepts() -> dict:
    """
    Extract high-level business concepts from the ontology.
    
    This analyzes the ontology to identify core business concepts like
    Customer, Vehicle, Account, Transaction, etc. and their purposes.
    
    Returns:
        dict: List of identified business concepts with their descriptions
    """
    classes = _loaded_data.get("classes", [])
    datatype_props = _loaded_data.get("datatype_properties", [])
    
    if not classes:
        return {"error": "No ontology loaded. Use load_ttl_ontology first."}
    
    # Analyze classes to extract business concepts
    concepts = []
    
    for cls in classes:
        # Extract business meaning from name, labels, comments
        concept = {
            "technical_name": cls["name"],
            "label": cls.get("label"),
            "definition": cls.get("definition"),
            "comment": cls.get("comment"),
        }
        
        # Count related properties
        prop_count = sum(
            1 for p in datatype_props 
            if p.get("domain") and cls["name"].lower() in p["domain"].lower()
        )
        concept["attribute_count"] = prop_count
        
        # Infer business purpose from name
        name_lower = cls["name"].lower()
        if "account" in name_lower:
            concept["inferred_purpose"] = "Represents a financial account or customer relationship"
        elif "customer" in name_lower or "consumer" in name_lower:
            concept["inferred_purpose"] = "Represents a customer or consumer entity"
        elif "survey" in name_lower or "nps" in name_lower:
            concept["inferred_purpose"] = "Captures customer feedback or satisfaction data"
        elif "profile" in name_lower:
            concept["inferred_purpose"] = "Stores user or customer profile information"
        elif "lookup" in name_lower or "master" in name_lower:
            concept["inferred_purpose"] = "Reference data for lookups and validation"
        elif "hist" in name_lower:
            concept["inferred_purpose"] = "Historical record for audit or trend analysis"
        elif "curr" in name_lower:
            concept["inferred_purpose"] = "Current/active state of the entity"
        else:
            concept["inferred_purpose"] = "Business entity (purpose to be determined from context)"
        
        concepts.append(concept)
    
    return {
        "total_concepts": len(concepts),
        "concepts": concepts,
    }


def get_business_rules() -> dict:
    """
    Identify implicit business rules from the ontology structure.
    
    Analyzes property constraints, domains, ranges, and cardinalities
    to extract business rules that are encoded in the data model.
    
    Returns:
        dict: List of inferred business rules with their evidence
    """
    datatype_props = _loaded_data.get("datatype_properties", [])
    object_props = _loaded_data.get("object_properties", [])
    classes = _loaded_data.get("classes", [])
    
    if not classes and not datatype_props:
        return {"error": "No ontology loaded. Use load_ttl_ontology first."}
    
    rules = []
    
    # Rule: Properties with multiple domains suggest shared concepts
    domain_to_props = defaultdict(list)
    for prop in datatype_props:
        if prop.get("domain"):
            # Handle multiple domains
            domain = prop["domain"]
            domain_to_props[domain].append(prop["name"])
    
    # Find properties shared across multiple entities
    for prop in datatype_props:
        prop_name = prop["name"]
        domains_with_prop = [d for d, props in domain_to_props.items() if prop_name in props]
        if len(domains_with_prop) > 1:
            rules.append({
                "rule_type": "Shared Attribute",
                "description": f"Property '{prop['label'] or prop_name}' appears across multiple entities",
                "entities_involved": [d.split('#')[-1] if '#' in d else d for d in domains_with_prop[:5]],
                "business_implication": "These entities share a common business attribute, suggesting a relationship or common parent concept",
            })
    
    # Rule: Indicator/Flag columns suggest business state rules
    for prop in datatype_props:
        prop_name = prop["name"].lower()
        if "indicator" in prop_name or "flag" in prop_name or prop.get("range") == str(XSD.boolean):
            rules.append({
                "rule_type": "Business State Flag",
                "description": f"Property '{prop.get('label') or prop['name']}' represents a business state or condition",
                "property": prop["name"],
                "domain": prop.get("domain", "").split('#')[-1] if prop.get("domain") else None,
                "business_implication": "This boolean flag likely controls business logic or eligibility rules",
            })
    
    # Rule: Date pairs suggest temporal business rules
    date_props_by_entity = defaultdict(list)
    for prop in datatype_props:
        if prop.get("range") and "date" in str(prop["range"]).lower():
            domain = prop.get("domain", "").split('#')[-1] if prop.get("domain") else "Unknown"
            date_props_by_entity[domain].append(prop["name"])
    
    for entity, date_props in date_props_by_entity.items():
        if len(date_props) >= 2:
            rules.append({
                "rule_type": "Temporal Business Rule",
                "description": f"Entity '{entity}' has multiple date fields suggesting lifecycle tracking",
                "entity": entity,
                "date_properties": date_props[:5],
                "business_implication": "Business processes track temporal aspects - start/end dates, effective periods, or audit trails",
            })
    
    # Deduplicate rules based on description
    seen = set()
    unique_rules = []
    for rule in rules:
        key = rule["description"]
        if key not in seen:
            seen.add(key)
            unique_rules.append(rule)
    
    return {
        "total_rules": len(unique_rules),
        "rules": unique_rules[:30],  # Limit output
    }


def get_relationship_semantics() -> dict:
    """
    Analyze and describe the semantic meaning of relationships in the ontology.
    
    Goes beyond technical foreign keys to explain what business relationships
    exist between entities.
    
    Returns:
        dict: List of relationships with their business semantic interpretation
    """
    object_props = _loaded_data.get("object_properties", [])
    datatype_props = _loaded_data.get("datatype_properties", [])
    classes = _loaded_data.get("classes", [])
    entities = _loaded_data.get("entities", {})
    
    if not classes:
        return {"error": "No ontology loaded. Use load_ttl_ontology first."}
    
    relationships = []
    
    # Analyze explicit object properties
    for prop in object_props:
        relationships.append({
            "type": "Explicit Object Property",
            "name": prop["name"],
            "label": prop.get("label"),
            "from_entity": prop.get("domain", "").split('#')[-1] if prop.get("domain") else None,
            "to_entity": prop.get("range", "").split('#')[-1] if prop.get("range") else None,
            "definition": prop.get("definition"),
        })
    
    # Infer relationships from shared ID columns
    id_columns = defaultdict(list)
    for prop in datatype_props:
        prop_name = prop["name"].lower()
        if "_id" in prop_name or "identifier" in prop_name:
            domain = prop.get("domain", "").split('#')[-1] if prop.get("domain") else "Unknown"
            id_columns[prop["name"]].append(domain)
    
    for id_col, entities_with_col in id_columns.items():
        if len(entities_with_col) > 1:
            relationships.append({
                "type": "Inferred from Shared ID",
                "linking_column": id_col,
                "entities_linked": entities_with_col[:5],
                "semantic_meaning": f"Entities are related through shared identifier '{id_col}'",
                "cardinality_hint": "Likely one-to-many or many-to-many relationship",
            })
    
    return {
        "total_relationships": len(relationships),
        "relationships": relationships,
    }


def get_data_lineage_hints() -> dict:
    """
    Extract data lineage hints from the ontology metadata.
    
    Looks for source system information, mapping metadata, and provenance
    details that help understand where data originates.
    
    Returns:
        dict: Data lineage information extracted from the ontology
    """
    g = _get_ttl_graph()
    if g is None:
        return {"error": "No ontology loaded. Use load_ttl_ontology first."}
    
    lineage_info = {
        "source_systems": set(),
        "business_owners": set(),
        "technical_owners": set(),
        "mappings": [],
    }
    
    # Look for ford: namespace properties
    ford_ns = Namespace("http://ford.com/ontology/platformford_credit_financials#")
    
    try:
        # Extract source systems
        for s, p, o in g.triples((None, ford_ns.sourceSystem, None)):
            lineage_info["source_systems"].add(str(o))
        
        # Extract business owners
        for s, p, o in g.triples((None, ford_ns.businessOwner, None)):
            lineage_info["business_owners"].add(str(o))
        
        # Extract technical owners
        for s, p, o in g.triples((None, ford_ns.technicalOwner, None)):
            lineage_info["technical_owners"].add(str(o))
        
        # Extract column mappings
        for s, p, o in g.triples((None, ford_ns.mappedFromColumn, None)):
            prop_name = str(s).split('#')[-1] if '#' in str(s) else str(s).split('/')[-1]
            lineage_info["mappings"].append({
                "property": prop_name,
                "source_column": str(o),
            })
    except Exception:
        pass  # Ford namespace may not exist
    
    return {
        "source_systems": list(lineage_info["source_systems"]),
        "business_owners": list(lineage_info["business_owners"]),
        "technical_owners": list(lineage_info["technical_owners"]),
        "sample_mappings": lineage_info["mappings"][:10],
        "total_mappings": len(lineage_info["mappings"]),
    }


def get_ontology_summary() -> dict:
    """
    Get a comprehensive summary of the loaded ontology.
    
    Provides an overview of all key elements for understanding the
    business semantic layer.
    
    Returns:
        dict: Complete summary of the ontology
    """
    classes = _loaded_data.get("classes", [])
    datatype_props = _loaded_data.get("datatype_properties", [])
    object_props = _loaded_data.get("object_properties", [])
    namespaces = _loaded_data.get("namespaces", {})
    domain = _loaded_data.get("domain")
    entities = _loaded_data.get("entities", {})
    
    if not classes and not entities:
        return {"error": "No data loaded. Use load_ttl_ontology and/or load_json_schema first."}
    
    return {
        "domain": domain,
        "ontology_statistics": {
            "classes": len(classes),
            "datatype_properties": len(datatype_props),
            "object_properties": len(object_props),
            "namespaces": len(namespaces),
        },
        "json_schema_statistics": {
            "entities": len(entities),
            "total_columns": sum(e.get("column_count", 0) for e in entities.values()),
        },
        "class_names": [c["name"] for c in classes[:20]],
        "entity_names": list(entities.keys())[:20],
        "namespaces": namespaces,
    }


def save_semantic_analysis(content: str, filename: Optional[str] = None) -> dict:
    """
    Save the business semantic analysis to a file.
    
    Args:
        content: The analysis content to save (Markdown, JSON, or text)
        filename: Optional filename (auto-generated if not provided)
    
    Returns:
        dict: Result of the save operation with file path
    """
    results_dir = get_results_directory()
    
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        domain = _loaded_data.get("domain", "ontology")
        filename = f"semantic_analysis_{domain}_{timestamp}.md"
    
    file_path = results_dir / filename
    
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return {
            "status": "success",
            "file_path": str(file_path),
            "filename": filename,
        }
    except Exception as e:
        return {"error": f"Failed to save file: {str(e)}"}

def save_semantic_analysis_gcs(content: str, filename: str, subfolder: Optional[str] = None) -> dict:
    """
    Save the business semantic analysis to Google Cloud Storage.
    
    Args:
        content: The TTL or analysis content to save
        filename: The filename for the file (e.g., "ford_credit_20260116_bizsem.ttl")
        subfolder: Optional subfolder within the GCS ontologies folder (e.g., domain name)
    
    Returns:
        dict: Result of the save operation with GCS path
    """
    try:
        # Use domain from loaded data as subfolder if not provided
        if not subfolder:
            subfolder = _loaded_data.get("domain", "semantic_analysis")
        
        gcs_path = GCSClient.upload_ttl(
            content=content,
            filename=filename,
            subfolder=subfolder
        )
        
        return {
            "status": "success",
            "gcs_path": gcs_path,
            "filename": filename,
            "subfolder": subfolder,
        }
    except Exception as e:
        return {"error": f"Failed to save to GCS: {str(e)}"}

def list_saved_results() -> dict:
    """
    List all saved analysis results in the results directory.
    
    Returns:
        dict: List of files in the results directory
    """
    results_dir = get_results_directory()
    
    files = []
    for f in results_dir.iterdir():
        if f.is_file():
            files.append({
                "name": f.name,
                "path": str(f),
                "size": f.stat().st_size,
                "modified": datetime.fromtimestamp(f.stat().st_mtime).isoformat(),
            })
    
    return {
        "results_directory": str(results_dir),
        "file_count": len(files),
        "files": sorted(files, key=lambda x: x["modified"], reverse=True),
    }

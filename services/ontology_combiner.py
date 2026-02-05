"""
Service for combining multiple TTL ontology files.

This module provides a shared function used by both:
- /ontology/stick endpoint (uploaded files)
- /pipeline/generate-business-semantics endpoint (generated files)
"""

from pathlib import Path
from typing import List, Union
from rdflib import Graph


def combine_ttl_files(file_paths: List[Union[str, Path]]) -> dict:
    """
    Combine multiple TTL files into a single unified ontology.
    
    Uses RDFlib Graph which stores triples as a set, providing:
    - Automatic deduplication of identical triples
    - Namespace prefix merging (first binding wins)
    - Proper TTL serialization
    
    Args:
        file_paths: List of paths to TTL files to combine
        
    Returns:
        dict with:
            - content: Combined TTL as string
            - files_processed: List of {filename, triples} for each input
            - total_input_triples: Sum of triples from all input files
            - combined_triples: Final triple count (after deduplication)
            - deduplicated_triples: Number of duplicate triples removed
            
    Raises:
        ValueError: If fewer than 2 files provided
        FileNotFoundError: If any file doesn't exist
    """
    if len(file_paths) < 2:
        raise ValueError("At least 2 TTL files are required to combine")
    
    combined_graph = Graph()
    files_processed = []
    total_triples = 0
    
    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {path}")
        
        with open(path, 'r') as f:
            content = f.read()
        
        # Parse into temporary graph
        file_graph = Graph()
        file_graph.parse(data=content, format="turtle")
        file_triples = len(file_graph)
        total_triples += file_triples
        
        files_processed.append({
            "filename": path.name,
            "triples": file_triples
        })
        
        # Merge triples into combined graph
        for triple in file_graph:
            combined_graph.add(triple)
        
        # Copy namespace bindings (first one wins due to override=False)
        for prefix, namespace in file_graph.namespaces():
            combined_graph.bind(prefix, namespace, override=False)
    
    # Serialize combined graph to TTL
    combined_ttl = combined_graph.serialize(format="turtle")
    
    return {
        "content": combined_ttl,
        "files_processed": files_processed,
        "total_input_triples": total_triples,
        "combined_triples": len(combined_graph),
        "deduplicated_triples": total_triples - len(combined_graph),
    }


def combine_ttl_content(ttl_contents: List[dict]) -> dict:
    """
    Combine multiple TTL content strings into a single unified ontology.
    
    This variant accepts TTL content directly (not file paths), useful for
    combining uploaded files or in-memory content.
    
    Args:
        ttl_contents: List of dicts with:
            - content: TTL string content
            - filename: Name for tracking (optional, defaults to "file_N")
        
    Returns:
        dict with same structure as combine_ttl_files()
        
    Raises:
        ValueError: If fewer than 2 contents provided
    """
    if len(ttl_contents) < 2:
        raise ValueError("At least 2 TTL contents are required to combine")
    
    combined_graph = Graph()
    files_processed = []
    total_triples = 0
    
    for i, item in enumerate(ttl_contents):
        content = item.get("content", item) if isinstance(item, dict) else item
        filename = item.get("filename", f"file_{i+1}") if isinstance(item, dict) else f"file_{i+1}"
        
        # Parse into temporary graph
        file_graph = Graph()
        file_graph.parse(data=content, format="turtle")
        file_triples = len(file_graph)
        total_triples += file_triples
        
        files_processed.append({
            "filename": filename,
            "triples": file_triples
        })
        
        # Merge triples into combined graph
        for triple in file_graph:
            combined_graph.add(triple)
        
        # Copy namespace bindings (first one wins due to override=False)
        for prefix, namespace in file_graph.namespaces():
            combined_graph.bind(prefix, namespace, override=False)
    
    # Serialize combined graph to TTL
    combined_ttl = combined_graph.serialize(format="turtle")
    
    return {
        "content": combined_ttl,
        "files_processed": files_processed,
        "total_input_triples": total_triples,
        "combined_triples": len(combined_graph),
        "deduplicated_triples": total_triples - len(combined_graph),
    }

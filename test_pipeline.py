#!/usr/bin/env python3
"""
Test script for the Pipeline API endpoint
Tests the complete Schema -> TTL -> Business Semantics pipeline

Usage:
    python test_pipeline.py [schema_file]
    
    If no schema_file is provided, defaults to assets/cdm_Ecommerce.json
"""

import sys
import json
import requests
from pathlib import Path

# Default schema path
DEFAULT_SCHEMA_PATH = Path(__file__).parent / "assets" / "cdm_Ecommerce.json"

def get_schema_path():
    """Get schema path from CLI argument or use default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return DEFAULT_SCHEMA_PATH

def load_ford_credit_schema():
    """Load the actual Ford Credit schema from file."""
    schema_path = get_schema_path()
    try:
        with open(schema_path, 'r') as f:
            schema_data = json.load(f)
        print(f"✅ Loaded schema from {schema_path}")
        print(f"   Tables: {len(schema_data.get('schemas', []))}")
        return schema_data
    except FileNotFoundError:
        print(f"❌ Schema file not found: {schema_path}")
        return None
    except json.JSONDecodeError as e:
        print(f"❌ Invalid JSON in schema file: {e}")
        return None

def test_pipeline_endpoint():
    """Test the new pipeline endpoint with actual Ford Credit schema."""
    
    BASE_URL = "http://localhost:8000"
    ENDPOINT = f"{BASE_URL}/api/pipeline/generate-business-semantics"
    
    print("=" * 80)
    print("Testing Pipeline: Ford Credit Schema → TTL → Business Semantics")
    print("=" * 80)
    
    # Load Ford Credit schema
    schema_data = load_ford_credit_schema()
    if not schema_data:
        print("❌ Cannot proceed without schema data")
        return
    
    # Check if API is running
    try:
        health = requests.get(f"{BASE_URL}/health", timeout=5)
        if health.status_code != 200:
            print("❌ API health check failed!")
            return
        print("✅ API is healthy")
    except requests.ConnectionError:
        print(f"❌ Cannot connect to API at {BASE_URL}")
        print("   Start the API with: uvicorn main:app --reload")
        return
    
    # Test pipeline endpoint
    print(f"\n📤 Sending request to: {ENDPOINT}")
    print(f"📋 Schema: {schema_data['domain']} with {len(schema_data['schemas'])} tables")
    
    try:
        response = requests.post(
            ENDPOINT,
            json=schema_data,
            timeout=300  # 5 minute timeout
        )
        
        print(f"\n📥 Response Status: {response.status_code}")
        print("-" * 80)
        
        if response.status_code == 200:
            result = response.json()
            
            print("✅ Pipeline completed successfully!")
            print(f"\nPipeline ID: {result.get('pipeline_id')}")
            print(f"Status: {result.get('status')}")
            
            # Show generated files
            files = result.get('files', {})
            print(f"\n📁 Generated Files ({len(files)}):")
            for file_type, file_path in files.items():
                file_exists = Path(file_path).exists() if file_path else False
                status = "✅" if file_exists else "❌"
                print(f"  {status} {file_type}: {file_path}")
            
            # Show metadata
            metadata = result.get('metadata', {})
            print(f"\n📊 Metadata:")
            for key, value in metadata.items():
                print(f"  {key}: {value}")
            
            # Show timing information
            timing = result.get('timing', {})
            print(f"\n⏱️  Timing Analysis:")
            for step, duration in timing.items():
                print(f"  {step}: {duration:.2f}s")
            
            # Show combined ontology info
            combined_ontology = result.get('combined_ontology')
            if combined_ontology:
                print(f"\n🔗 Combined Ontology:")
                print(f"  Message: {combined_ontology.get('message')}")
                print(f"  Input triples: {combined_ontology.get('total_input_triples')}")
                print(f"  Output triples: {combined_ontology.get('combined_triples')}")
                print(f"  Deduplicated: {combined_ontology.get('deduplicated_triples')}")
                print(f"  File size: {combined_ontology.get('combined_file_size')} bytes")
                print(f"  Total lines: {combined_ontology.get('total_lines')}")
                
                # Show content preview
                preview = combined_ontology.get('preview')
                if preview:
                    print(f"\n📄 Combined Ontology Preview:")
                    print("─" * 60)
                    print(preview[:1000])  # Show first 1000 chars
                    if len(preview) > 1000:
                        print("\n... (preview truncated)")
                    print("─" * 60)
                
                # Option to show full content (commented out to avoid spam)
                # full_content = combined_ontology.get('content')
                # if full_content:
                #     print(f"\n📋 Full Combined Ontology Content:")
                #     print(full_content)
            
            # Check file contents
            print(f"\n🔍 File Analysis:")
            for file_type, file_path in files.items():
                if file_path and Path(file_path).exists():
                    file_size = Path(file_path).stat().st_size
                    print(f"  {file_type}: {file_size:,} bytes")
                    
                    # Sample first few lines for TTL files
                    if file_path.endswith('.ttl'):
                        try:
                            with open(file_path, 'r') as f:
                                lines = f.readlines()[:5]
                            print(f"    Preview: {len(lines)} lines")
                            for line in lines[:3]:
                                print(f"      {line.strip()}")
                            if len(lines) > 3:
                                print(f"      ... ({len(lines) - 3} more lines)")
                        except Exception as e:
                            print(f"    Preview error: {e}")
            
        else:
            print("❌ Pipeline failed!")
            try:
                error_details = response.json()
                print(f"Error: {error_details}")
            except:
                print(f"Raw error: {response.text}")
            
    except requests.Timeout:
        print("⏰ Request timed out - pipeline may still be running")
    except Exception as e:
        print(f"❌ Request failed: {e}")


def test_pipeline_health():
    """Test the pipeline health endpoint."""
    
    BASE_URL = "http://localhost:8000"
    ENDPOINT = f"{BASE_URL}/api/pipeline/health"
    
    print("\n" + "=" * 40)
    print("Testing Pipeline Health")
    print("=" * 40)
    
    try:
        response = requests.get(ENDPOINT, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Pipeline service is healthy")
            
            services = result.get('services', {})
            for service, status in services.items():
                icon = "✅" if status == "available" else "❌"
                print(f"  {icon} {service}: {status}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Health check error: {e}")


if __name__ == "__main__":
    test_pipeline_health()
    test_pipeline_endpoint()
# Ontology Manager API

A FastAPI application for generating RDF/TTL ontologies, managing graph data in Neo4j, and running AI-powered agents for business semantics analysis.

## Features

- **Ontology Generation**: Convert JSON schema definitions to RDF/TTL ontology files
- **Cloud Storage**: Store ontologies in Google Cloud Storage and track metadata in BigQuery
- **Neo4j Integration**: Full CRUD operations for nodes and relationships
- **AI Agents**: ADK-powered agents for business semantics analysis with session management
- **SSE Streaming**: Real-time streaming responses from AI agents

## Setup

### Prerequisites

- Python 3.9+
- Neo4j Database (for graph operations)
- Google Cloud Project (for GCS/BigQuery storage)
- Google API Key (for ADK agents)

### Installation

1. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy the environment file and configure:
   ```bash
   cp .env.example .env
   ```

4. Update `.env` with your configuration:
   ```env
   # Google Cloud
   GCP_PROJECT_ID=your-project-id
   GCS_BUCKET_NAME=your-bucket
   BQ_ONTOLOGY_DATASET=your_dataset
   
   # Neo4j
   NEO4J_URI=bolt://localhost:7687
   NEO4J_USER=neo4j
   NEO4J_PASSWORD=your_password
   
   # AI Agents
   GOOGLE_API_KEY=your-api-key
   SESSION_DB_PATH=./sessions.db
   ```

## Running the Application

### Development

```bash
uvicorn main:app --reload
```

### Production

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Documentation

Once running, access the interactive API docs at:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

All API endpoints are prefixed with `/api`.

### General

| Method | Endpoint  | Description       |
|--------|-----------|-------------------|
| GET    | `/`       | Root endpoint     |
| GET    | `/health` | Health check      |

### Ontology Operations (`/api/ontology`)

| Method | Endpoint                      | Description                                    |
|--------|-------------------------------|------------------------------------------------|
| POST   | `/api/ontology/generate`      | Generate TTL ontology from JSON body           |
| POST   | `/api/ontology/generate/upload` | Generate TTL ontology from uploaded JSON file |
| POST   | `/api/ontology/stick`         | Combine multiple TTL files (returns JSON)      |
| POST   | `/api/ontology/stick/download`| Combine TTL files (returns downloadable file)  |
| GET    | `/api/ontology/`              | List all ontologies                            |
| GET    | `/api/ontology/{uuid}`        | Get ontology by UUID                           |
| PATCH  | `/api/ontology/{uuid}`        | Update ontology metadata                       |

### Pipeline Operations (`/api/ontology/pipeline`)

Full AI-powered pipeline that generates base TTL, runs business semantics agent, and combines all ontologies.

| Method | Endpoint                                  | Description                                    |
|--------|-------------------------------------------|------------------------------------------------|
| POST   | `/api/ontology/pipeline/generate`         | Full pipeline from JSON body                   |
| POST   | `/api/ontology/pipeline/generate/upload`  | Full pipeline from uploaded JSON file          |
| GET    | `/api/ontology/pipeline/status/{id}`      | Get pipeline status                            |
| GET    | `/api/ontology/pipeline/health`           | Check pipeline service health                  |

### Agent Operations (`/api/agents`)

| Method | Endpoint                                  | Description                              |
|--------|-------------------------------------------|------------------------------------------|
| GET    | `/api/agents/`                            | List all available agents                |
| GET    | `/api/agents/health`                      | Check agent services health              |
| GET    | `/api/agents/{agent_id}/info`             | Get detailed agent information           |
| POST   | `/api/agents/chat`                        | Chat with agent (synchronous)            |
| POST   | `/api/agents/chat/stream`                 | Chat with agent (SSE streaming)          |
| POST   | `/api/agents/sessions/create`             | Create a new session                     |
| GET    | `/api/agents/sessions/{user_id}`          | List user sessions                       |
| GET    | `/api/agents/sessions/{user_id}/{session_id}` | Get session details                  |
| DELETE | `/api/agents/sessions/{user_id}/{session_id}` | Delete a session                     |
| GET    | `/api/agents/sessions/by-agent/{agent_id}`    | List sessions by agent               |

### Neo4j Graph Operations (`/api/graph/neo`)

#### Nodes

| Method | Endpoint                              | Description                |
|--------|---------------------------------------|----------------------------|
| GET    | `/api/graph/neo/health`               | Check Neo4j connectivity   |
| POST   | `/api/graph/neo/nodes`                | Create a node              |
| GET    | `/api/graph/neo/nodes?label=X`        | Get nodes by label         |
| GET    | `/api/graph/neo/nodes/{node_id}`      | Get node by element ID     |
| PUT    | `/api/graph/neo/nodes/{node_id}`      | Update node properties     |
| DELETE | `/api/graph/neo/nodes/{node_id}`      | Delete node                |

#### Relationships

| Method | Endpoint                                        | Description                  |
|--------|-------------------------------------------------|------------------------------|
| POST   | `/api/graph/neo/relationships`                  | Create a relationship        |
| GET    | `/api/graph/neo/relationships/{rel_id}`         | Get relationship by ID       |
| GET    | `/api/graph/neo/nodes/{node_id}/relationships`  | Get node's relationships     |
| PUT    | `/api/graph/neo/relationships/{rel_id}`         | Update relationship          |
| DELETE | `/api/graph/neo/relationships/{rel_id}`         | Delete relationship          |

#### Queries

| Method | Endpoint                | Description                |
|--------|-------------------------|----------------------------|
| POST   | `/api/graph/neo/query`  | Execute custom Cypher query|

## Example Usage

### Chat with an Agent

```bash
# Synchronous chat
curl -X POST http://127.0.0.1:8000/api/agents/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Analyze assets/ford_credit_financials.ttl with schema assets/schema.json",
    "agent_id": "biz_semantics_genv2",
    "user_id": "user1"
  }'
```

### Stream Agent Responses (SSE)

```bash
curl -X POST http://127.0.0.1:8000/api/agents/chat/stream \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Analyze my ontology",
    "agent_id": "biz_semantics_genv2",
    "user_id": "user1"
  }'
```

### Generate Ontology

```bash
# From JSON body
curl -X POST http://127.0.0.1:8000/api/ontology/generate \
  -H "Content-Type: application/json" \
  -d '{
    "domain": "my_domain",
    "schemas": [
      {
        "dataset_id": "dataset_1",
        "name": "project.dataset.table",
        "project_id": "project",
        "table_id": "my_table",
        "type": "bigquery",
        "columns": [
          {"name": "id", "description": {"current": "Primary key"}},
          {"name": "name", "description": {"current": "Name field"}}
        ]
      }
    ],
    "user_email": "user@example.com"
  }'

# From uploaded JSON file
curl -X POST http://127.0.0.1:8000/api/ontology/generate/upload \
  -F "file=@assets/cdm_Ecommerce.json"
```

### Combine (Stick) TTL Files

```bash
# Combine multiple TTL files
curl -X POST http://127.0.0.1:8000/api/ontology/stick \
  -F "files=@assets/ontologies/base.ttl" \
  -F "files=@assets/ontologies/bizsem.ttl" \
  -F "files=@assets/ontologies/glue.ttl"

# Combine and download as file
curl -X POST http://127.0.0.1:8000/api/ontology/stick/download \
  -F "files=@assets/ontologies/base.ttl" \
  -F "files=@assets/ontologies/bizsem.ttl" \
  -o combined_ontology.ttl
```

### Run Full Pipeline

```bash
# From JSON body
curl -X POST http://127.0.0.1:8000/api/ontology/pipeline/generate \
  -H "Content-Type: application/json" \
  -d '{
    "domain": "ecommerce",
    "schemas": [...],
    "user_email": "user@example.com"
  }'

# From uploaded JSON file
curl -X POST http://127.0.0.1:8000/api/ontology/pipeline/generate/upload \
  -F "file=@assets/cdm_Ecommerce.json" \
  -F "agent_id=biz_semantics_genv2" \
  -F "user_id=pipeline_user"
```

### Create a Neo4j Node

```bash
curl -X POST http://127.0.0.1:8000/api/graph/neo/nodes \
  -H "Content-Type: application/json" \
  -d '{
    "labels": ["Person"],
    "properties": {"name": "Alice", "age": 30}
  }'
```

## Available Agents

### biz_semantics_genv2

Business Semantics Pipeline V2 - Analyzes ontologies and generates business semantic and glue ontologies.

**Sub-agents:**
1. **LoaderAgent** - Loads TTL ontology and JSON schema files
2. **AnalyzerAgent** - Analyzes ontology to extract business semantics
3. **BizSemGeneratorAgent** - Generates business semantic ontology TTL
4. **GlueGeneratorAgent** - Generates glue ontology mapping technical to business concepts
5. **SaverAgent** - Saves generated TTL files

## Project Structure

```
ontoGenerator1.0/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── test_pipeline.py        # Pipeline test script
├── .env.example           # Environment variables template
├── routers/
│   ├── agents.py          # Agent REST API endpoints
│   ├── graph.py           # Neo4j graph operations
│   ├── ontology.py        # Ontology generation & combining endpoints
│   └── pipeline.py        # Full pipeline orchestration endpoints
├── services/
│   ├── bigquery_client.py # BigQuery operations
│   ├── gcs_client.py      # Google Cloud Storage operations
│   ├── neo4j_client.py    # Neo4j database client
│   ├── ontology_generator.py # TTL generation logic
│   ├── ontology_combiner.py  # TTL combining/merging logic
│   └── pipeline_service.py   # Business semantics agent service
├── models/
│   └── schema.py          # Pydantic models
├── agents/
│   └── biz_semantics_genv2/
│       ├── agent.py       # Agent definitions
│       └── tools.py       # Agent tools
└── assets/
    └── ontologies/        # Generated ontology files
```

## Testing the Pipeline

### Quick Start - Run the Complete Pipeline

The easiest way to test the entire workflow is using the provided test script:

```bash
python3 test_pipeline.py
```

This **single command** performs all pipeline operations:
- ✅ Converts JSON schema to base TTL ontology
- ✅ Prepares schema files for AI analysis
- ✅ Runs business semantics agent for intelligent analysis
- ✅ Generates business semantic and glue ontologies
- ✅ Combines all 3 ontologies (base + bizsem + glue) into unified output
- ✅ Uploads combined ontology to Google Cloud Storage
- ✅ Returns all 4 TTL files + metadata + timing analysis

### Prerequisites for Testing

Ensure the following services are running:

```bash
# Terminal 1: Start the API
uvicorn main:app --reload

# Terminal 2: Start Neo4j (if needed for graph import)
# Verify Neo4j is running on localhost:7687
```

### Expected Output

When you run `test_pipeline.py`, you'll see:

```
========================================
Testing Pipeline Health
========================================
✅ Pipeline service is healthy
  ✅ ontology_generator: available
  ✅ business_semantics_agent: available

================================================================================
Testing Pipeline: Ford Credit Schema → TTL → Business Semantics
================================================================================
✅ Loaded Ford Credit schema with 17 tables
✅ API is healthy

📤 Sending request to: http://localhost:8000/api/pipeline/generate-business-semantics
📋 Schema: ford_credit_financials with 17 tables

📥 Response Status: 200
✅ Pipeline completed successfully!

Pipeline ID: 243f8b19
Status: success

📁 Generated Files (4):
  ✅ base_ttl: assets/ontologies/ford_credit_financials_20260118_213416_data_rel.ttl
  ✅ business_semantics: assets/ontologies/ford_credit_financials_20260118_213416_data_rel_bizsem.ttl
  ✅ glue_mapping: assets/ontologies/ford_credit_financials_20260118_213416_data_rel_glue.ttl
  ✅ combined_ontology: assets/ontologies/ford_credit_financials_20260118_213416_data_rel_combined.ttl

⏱️  Timing Analysis:
  step1_generate_base_ttl: 0.30s
  step2_prepare_temp_files: 0.01s
  step3_run_agent: 126.22s
  step4_locate_files: 0.00s
  step5_combine_ontologies: 0.01s
  total_pipeline_time: 126.54s
```

### What the Pipeline Does

| Step | Operation | Time | Output |
|------|-----------|------|--------|
| 1 | Generate base TTL from JSON schema | ~0.3s | `*_data_rel.ttl` |
| 2 | Prepare temporary schema files | ~0.01s | Temp JSON file |
| 3 | Run AI agent for business semantics | ~106-126s | `*_bizsem.ttl` + `*_glue.ttl` |
| 4 | Locate generated files | ~0.01s | File paths |
| 5 | Combine all 3 ontologies + upload to GCS | ~0.01s | `*_combined.ttl` |

**Total Time:** ~2 minutes ⏱️

### Manual API Testing (Alternative)

If you prefer to test via curl instead of the script:

```bash
curl -X POST http://127.0.0.1:8000/api/pipeline/generate-business-semantics \
  -H "Content-Type: application/json" \
  -d '{
    "domain": "ecommerce_vehicle_orders",
    "schemas": [
      {
        "table_name": "consumer",
        "columns": [
          {"name": "consumer_id", "type": "integer"},
          {"name": "email", "type": "string"},
          {"name": "phone", "type": "string"}
        ]
      }
    ],
    "user_email": "user@ford.com"
  }'
```

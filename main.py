from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

from services.neo4j_client import Neo4jClient
from routers import graph, ontology, agents, pipeline, pipeline_stream

# Load environment variables from .env file
load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup - initialize session database
    await agents.init_session_db()
    yield
    # Shutdown - close Neo4j connection
    Neo4jClient.close()

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

# CORS configuration - Allow your UI to connect
# Update with your UI's domain when deploying
ALLOWED_ORIGINS = [
    "http://localhost",
    "http://localhost:3000",  
    "http://localhost:8080",  
    "http://localhost:5173",  
    "*"  
]

app = FastAPI(
    title=os.getenv("APP_TITLE", "Ontology Manager API"),
    description=os.getenv("APP_DESCRIPTION", "API for ontology generation and agent operations"),
    version=os.getenv("APP_VERSION", "1.0.0"),
    lifespan=lifespan,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers with /api prefix
app.include_router(pipeline.router, prefix="/api")
app.include_router(pipeline_stream.router, prefix="/api")
app.include_router(ontology.router, prefix="/api")
app.include_router(agents.router, prefix="/api")
app.include_router(graph.router, prefix="/api")


@app.get("/")
async def root():
    return {"message": "Ontology Manager API", "docs": "/docs"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

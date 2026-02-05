from typing import Any, Optional
from pydantic import BaseModel, Field


# Node models
class NodeCreate(BaseModel):
    labels: list[str] = Field(default=["Node"], description="Node labels")
    properties: dict[str, Any] = Field(default={}, description="Node properties")


class NodeUpdate(BaseModel):
    properties: dict[str, Any] = Field(..., description="Properties to update/add")


class NodeResponse(BaseModel):
    id: str
    labels: list[str]
    properties: dict[str, Any]


# Relationship models
class RelationshipCreate(BaseModel):
    start_node_id: str = Field(..., description="Element ID of the start node")
    end_node_id: str = Field(..., description="Element ID of the end node")
    type: str = Field(..., description="Relationship type")
    properties: Optional[dict[str, Any]] = Field(default={}, description="Relationship properties")


class RelationshipUpdate(BaseModel):
    properties: dict[str, Any] = Field(..., description="Properties to update/add")


class RelationshipResponse(BaseModel):
    id: str
    type: str
    start_node_id: str
    end_node_id: str
    properties: dict[str, Any]


# Query models
class CypherQuery(BaseModel):
    query: str = Field(..., description="Cypher query to execute")
    parameters: Optional[dict[str, Any]] = Field(default={}, description="Query parameters")


class CypherResponse(BaseModel):
    results: list[dict[str, Any]]
    count: int

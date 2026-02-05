from typing import Any, Optional
from pydantic import BaseModel, Field


class ColumnDescription(BaseModel):
    current: Optional[str] = ""
    generated: Optional[str] = None


class Column(BaseModel):
    name: str
    description: Optional[ColumnDescription] = None
    data_type: Optional[str] = Field(None, alias="dataType")

    class Config:
        populate_by_name = True


class Schema(BaseModel):
    dataset_id: str
    name: str
    project_id: str
    table_id: str
    type: str = "bigquery"
    columns: list[Column] = []


class SchemaRequest(BaseModel):
    domain: str
    schemas: list[Schema]
    user_email: Optional[str] = "unknown@example.com"
    supplemental_data: Optional[str] = None


class OntologyResponse(BaseModel):
    message: str
    output_path: str
    domain: str
    table_count: int
    column_count: int

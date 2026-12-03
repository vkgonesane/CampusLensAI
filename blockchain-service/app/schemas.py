from typing import Any
from pydantic import BaseModel, Field


class AuditRequest(BaseModel):
    record_id: str = Field(min_length=1, max_length=128)
    data: dict[str, Any]

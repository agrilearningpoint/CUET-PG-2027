from pydantic import BaseModel, Field
from typing import Optional, Literal

class TopicMapping(BaseModel):
    status: Literal["confirmed", "partially_relevant", "unverified", "outside_scope"] = "unverified"
    reference: Optional[str] = None
    note: Optional[str] = "No official CUET PG syllabus reference verified."

class AgentConfig(BaseModel):
    exam: str = "CUET PG Agriculture 2027"
    language: Literal["bilingual", "english", "hindi"] = "bilingual"
    brand_primary: str = "#14512F"
    brand_accent: str = "#C89F2A"
    max_sections: int = 13
    required_revision_points: int = 10

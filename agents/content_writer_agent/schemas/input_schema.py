from pydantic import BaseModel, Field, field_validator
from typing import Optional, Literal, List
from core.schemas.common import TopicMapping


class ContentWriterInput(BaseModel):
    topic: str = Field(..., min_length=1, description="Agriculture topic name")
    exam: str = "CUET PG Agriculture 2027"
    language: Literal["bilingual", "english", "hindi"] = "bilingual"
    subject: Optional[str] = None
    syllabus_reference: Optional[str] = None
    target_depth: Literal["overview", "standard", "deep"] = "deep"
    output_type: Literal["study_chapter", "revision_sheet", "mock_test"] = "study_chapter"
    expected_mcq_count: int = Field(default=5, ge=1, le=20)
    include_examples: bool = True
    include_comparison_tables: bool = True
    include_revision_notes: bool = True
    syllabus_mapping: TopicMapping = Field(default_factory=TopicMapping)

    @field_validator("topic")
    @classmethod
    def topic_not_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("Topic must be non-empty.")
        return v.strip()

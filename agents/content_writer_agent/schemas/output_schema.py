from pydantic import BaseModel, Field
from typing import List, Optional, Literal


class Section(BaseModel):
    section_id: str
    heading_devanagari: Optional[str] = None
    heading_english: str
    content_blocks: List[str] = Field(default_factory=list)
    tables: List[str] = Field(default_factory=list)
    diagram_briefs: List[str] = Field(default_factory=list)
    terminology: List[str] = Field(default_factory=list)
    quality_status: Literal["PASS", "WARNING", "FAIL"] = "PASS"


class MCQ(BaseModel):
    qid: str
    question: str
    options: List[str] = Field(..., min_length=4, max_length=4)
    correct: Literal["A", "B", "C", "D"]
    explanation_correct: str
    explanation_incorrect: List[str] = Field(default_factory=list)
    difficulty: Literal["easy", "medium", "hard"] = "medium"
    concept_tested: str


class QualityReport(BaseModel):
    status: Literal["PASS", "WARNING", "FAIL"] = "PASS"
    missing_sections: List[str] = Field(default_factory=list)
    invalid_mcq: List[str] = Field(default_factory=list)
    duplicate_questions: int = 0
    empty_sections: int = 0
    revision_points_count: int = 0
    notes: List[str] = Field(default_factory=list)


class ContentWriterOutput(BaseModel):
    project_id: str = "agri-quiz-world"
    agent_id: str = "content_writer"
    exam: str = "CUET PG Agriculture 2027"
    topic: str = ""
    subject: Optional[str] = None
    syllabus_mapping: str = "unverified"
    language: str = "bilingual"
    chapter_title: str = ""
    learning_objectives: List[str] = Field(default_factory=list)
    sections: List[Section] = Field(default_factory=list)
    mcqs: List[MCQ] = Field(default_factory=list)
    pyq_records: List[str] = Field(default_factory=list)
    terminology: List[str] = Field(default_factory=list)
    tables: List[str] = Field(default_factory=list)
    diagram_briefs: List[str] = Field(default_factory=list)
    revision_points: List[str] = Field(default_factory=list)
    quality_report: QualityReport = Field(default_factory=QualityReport)
    generation_metadata: dict = Field(default_factory=dict)

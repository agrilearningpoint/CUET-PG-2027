from agents.content_writer_agent.schemas.input_schema import ContentWriterInput
from agents.content_writer_agent.schemas.output_schema import ContentWriterOutput, Section, MCQ, QualityReport
from typing import Dict, List

class Generator:
    def __init__(self, mock_provider: bool = True):
        self.mock_provider = mock_provider

    def generate(self, inp: ContentWriterInput, plan: Dict) -> ContentWriterOutput:
        out = ContentWriterOutput(
            topic=inp.topic,
            exam=inp.exam,
            chapter_title=f"{inp.topic} — Deep Note",
            language=inp.language,
            syllabus_mapping=str(inp.syllabus_mapping.status) if inp.syllabus_mapping else "unverified",
        )
        # Mock sections per plan
        for s in plan.get("sections", []):
            out.sections.append(Section(
                section_id=s["id"],
                heading_english=s["title"],
                content_blocks=[f"Exam-level explanation for {inp.topic} — section {s['id']}. Teacher-style, bilingual, with definitions, examples, and exam traps."],
                terminology=["USLE", "N-fixation", "Monoculture", "Legume"],
                quality_status="PASS",
            ))
        # Mock MCQs
        for i in range(min(inp.expected_mcq_count, 5)):
            out.mcqs.append(MCQ(
                qid=f"Q{i+1}",
                question=f"What is the correct answer regarding {inp.topic}?",
                options=["A. Option A", "B. Option B", "C. Correct option", "D. Option D"],
                correct="C",
                explanation_correct=f"Correct because it matches standard {inp.topic} principles.",
                explanation_incorrect=["Incorrect: misconception.", "Incorrect: partial truth.", "Incorrect: opposite.", "Incorrect: out of scope."],
                difficulty="medium",
                concept_tested=f"{inp.topic} core concept",
            ))
        # Mock revision points (exactly 10)
        out.revision_points = [
            f"Point {i+1}: Key memory line for {inp.topic}." for i in range(10)
        ]
        out.quality_report = QualityReport(status="PASS", revision_points_count=10)
        out.generation_metadata = {"mock_provider": self.mock_provider, "plan": plan}
        return out

from agents.content_writer_agent.schemas.input_schema import ContentWriterInput
from agents.content_writer_agent.schemas.section_schema import SectionDefinition
from typing import List, Dict

class Planner:
    DEFAULT_SECTIONS = [
        ("1","Cover"), ("2","What Is"), ("3","Definitions"), ("4","Classification"),
        ("5","Key Facts"), ("6","Process"), ("7","Detailed Explanation"), ("8","Comparison"),
        ("9","Indian Examples"), ("10","Exam MCQs"), ("11","PYQ Trace"),
        ("12","Traps"), ("13","Last Minute Revision")
    ]

    def plan(self, inp: ContentWriterInput) -> Dict:
        sections = [{"id": sid, "title": title, "required": True} for sid, title in self.DEFAULT_SECTIONS]
        # Adjust for output_type
        if inp.output_type == "revision_sheet":
            sections = [s for s in sections if s["title"] in ("Last Minute Revision","Cover","Key Facts")]
        return {"sections": sections, "mcq_target": inp.expected_mcq_count, "revision_target": 10}

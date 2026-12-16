"""Content Writer Agent — Orchestrator."""
from typing import Optional
from agents.content_writer_agent.schemas.input_schema import ContentWriterInput
from agents.content_writer_agent.schemas.output_schema import ContentWriterOutput, QualityReport
from agents.content_writer_agent.planner import Planner
from agents.content_writer_agent.generator import Generator
from agents.content_writer_agent.editor import Editor
from agents.content_writer_agent.quality_checker import QualityChecker
from core.config import Settings

class ContentWriterAgent:
    def __init__(self, settings: Optional[Settings] = None):
        self.settings = settings or Settings()
        self.planner = Planner()
        self.generator = Generator(mock_provider=self.settings.mock_provider)
        self.editor = Editor(language_mode=self.settings.language if hasattr(self.settings, "language") else "bilingual")
        self.quality_checker = QualityChecker()

    def run(self, inp: ContentWriterInput) -> ContentWriterOutput:
        if not inp.topic or not inp.topic.strip():
            raise ValueError("Topic is required.")
        # Planning
        plan = self.planner.plan(inp)
        # Generation (mock if no provider)
        raw = self.generator.generate(inp, plan)
        # Editing
        edited = self.editor.edit(raw, inp.language)
        # Quality check
        report = self.quality_checker.check(edited, inp)
        edited.quality_report = report
        if report.status == "FAIL":
            edited.generation_metadata["blocked"] = True
        edited.generation_metadata["plan"] = plan
        return edited

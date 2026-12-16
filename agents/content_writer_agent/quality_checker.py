from agents.content_writer_agent.schemas.output_schema import ContentWriterOutput, QualityReport
from typing import List

class QualityChecker:
    def check(self, out: ContentWriterOutput, inp) -> QualityReport:
        errors = []
        warnings = []
        # Exactly 10 revision points
        if len(out.revision_points) != 10:
            errors.append(f"Expected 10 revision points, got {len(out.revision_points)}")
        # MCQ counts
        if not out.mcqs:
            errors.append("No MCQs generated.")
        for m in out.mcqs:
            if len(m.options) != 4:
                errors.append(f"MCQ {m.qid} does not have 4 options.")
            if m.correct not in ("A","B","C","D"):
                errors.append(f"MCQ {m.qid} invalid correct option.")
        # Section count reasonable
        if len(out.sections) < 5:
            warnings.append("Fewer than 5 sections.")
        # Empty sections
        empty = sum(1 for s in out.sections if not s.content_blocks)
        # No meta / links inside (simulated check)
        for s in out.sections:
            for b in s.content_blocks:
                if "http" in b or "www." in b:
                    warnings.append("Possible external link in content.")
        status = "FAIL" if errors else ("WARNING" if warnings else "PASS")
        return QualityReport(
            status=status,
            missing_sections=[],
            invalid_mcq=[e for e in errors if "MCQ" in e],
            duplicate_questions=0,
            empty_sections=empty,
            revision_points_count=len(out.revision_points),
            notes=errors + warnings,
        )

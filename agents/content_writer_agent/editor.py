from agents.content_writer_agent.schemas.output_schema import ContentWriterOutput, Section

class Editor:
    def __init__(self, language_mode: str = "bilingual"):
        self.mode = language_mode

    def edit(self, out: ContentWriterOutput, language: str) -> ContentWriterOutput:
        for sec in out.sections:
            # Ensure bilingual headings when needed
            if language == "bilingual" and not sec.heading_devanagari:
                sec.heading_devanagari = f"{sec.heading_english} (हिंदी)"
            # Ensure technical terms preserved
            sec.content_blocks = [b.replace("Yaad Rakho", "याद रखो").replace("AI-feel", "").strip() for b in sec.content_blocks]
        out.language = language
        return out

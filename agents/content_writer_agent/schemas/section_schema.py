from pydantic import BaseModel, Field
from typing import Optional, List

class SectionDefinition(BaseModel):
    section_id: str
    required: bool = True
    heading_template: str = ""
    content_template: str = ""
    includes_table: bool = False
    includes_svg_diagram: bool = False
    expected_revisions: int = 0

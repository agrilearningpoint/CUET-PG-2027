import os
from pydantic import BaseModel, Field
from core.schemas.common import AgentConfig

class Settings(BaseModel):
    project_name: str = "Agri Quiz World"
    agent_version: str = "content_writer_v2.0.0"
    log_level: str = "INFO"
    mock_provider: bool = True
    brand_palette: dict = Field(default_factory=lambda: {"primary":"#14512F","accent":"#C89F2A","bg":"#FFFDF6"})
    config_path: str = os.getenv("CONFIG_PATH", "config/settings.yaml")

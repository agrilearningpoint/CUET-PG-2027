from agents.content_writer_agent.agent import ContentWriterAgent
from agents.content_writer_agent.schemas.input_schema import ContentWriterInput

def test_full_pipeline_mock():
    agent = ContentWriterAgent()
    inp = ContentWriterInput(topic="Crop Rotation", language="bilingual")
    out = agent.run(inp)
    assert out.topic == "Crop Rotation"
    assert len(out.sections) >= 5
    assert len(out.revision_points) == 10
    assert out.quality_report.status in ("PASS","WARNING")

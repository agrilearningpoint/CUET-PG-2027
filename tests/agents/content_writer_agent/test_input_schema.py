from agents.content_writer_agent.schemas.input_schema import ContentWriterInput

def test_valid_input():
    inp = ContentWriterInput(topic="Soil Erosion", exam="CUET PG Agriculture 2027")
    assert inp.topic == "Soil Erosion"

def test_empty_topic_fails():
    try:
        ContentWriterInput(topic="")
        assert False, "Should raise"
    except Exception:
        pass

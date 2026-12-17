import pytest
from pydantic import ValidationError
from agents.content_writer_agent.schemas.input_schema import ContentWriterInput
from agents.content_writer_agent.schemas.output_schema import MCQ


def test_topic_strips_surrounding_whitespace():
    inp = ContentWriterInput(topic="   Tillage & Seedbed Preparation   ")
    assert inp.topic == "Tillage & Seedbed Preparation"


def test_whitespace_only_topic_fails():
    with pytest.raises(ValidationError):
        ContentWriterInput(topic="    ")


def test_mcq_requires_exact_four_options():
    with pytest.raises(ValidationError):
        MCQ(
            qid="Q1",
            question="Sample?",
            options=["A", "B", "C"],
            correct="A",
            explanation_correct="Correct.",
            concept_tested="Tillage",
        )
    with pytest.raises(ValidationError):
        MCQ(
            qid="Q2",
            question="Sample?",
            options=["A", "B", "C", "D", "E"],
            correct="A",
            explanation_correct="Correct.",
            concept_tested="Tillage",
        )


def test_mcq_valid_four_options():
    mcq = MCQ(
        qid="Q1",
        question="Primary tillage depth is?",
        options=["5-10 cm", "15-30 cm", "40-50 cm", "0-2 cm"],
        correct="B",
        explanation_correct="Primary tillage operates at 15-30 cm.",
        concept_tested="Primary tillage",
    )
    assert len(mcq.options) == 4
    assert mcq.correct == "B"

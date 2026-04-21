from app.agents.prompts.system_prompt import SystemPrompt
from app.schema.evalution_schema import EvaluationSchema
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from app.agents.state import EssayEvolutionState
from app.core.logger import get_logger

load_dotenv()

logger = get_logger(__name__)

_model = ChatOpenAI(model="gpt-4.1", temperature=1.2)

structured_llm = _model.with_structured_output(EvaluationSchema)


def _evaluate(dimension: str, essay: str, prompt: str):
    logger.info("Evaluating '%s' (essay length=%d chars)", dimension, len(essay))
    message = [
        {"role": "system", "content": SystemPrompt.base_prompt},
        {"role": "user", "content": essay},
        {"role": "system", "content": prompt},
    ]
    response = structured_llm.invoke(message)
    logger.info("Evaluated '%s' -> rating=%s", dimension, response.rating)
    return response


def evaluate_topic_understanding(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("topic_understanding", state["essay"], SystemPrompt.topic_understanding_prompt)
    return {
        "topic_feedback": response.feedback,
        "topic_rating": response.rating,
    }


def evaluate_keywords(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("keywords", state["essay"], SystemPrompt.keywords_prompt)
    return {
        "keywords_feedback": response.feedback,
        "keywords_rating": response.rating,
    }


def evaluate_scope(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("scope", state["essay"], SystemPrompt.scope_prompt)
    return {
        "scope_feedback": response.feedback,
        "scope_rating": response.rating,
    }


def evaluate_introduction_style(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("introduction_style", state["essay"], SystemPrompt.introduction_style_prompt)
    return {
        "introduction_style_feedback": response.feedback,
        "introduction_style_rating": response.rating,
    }


def evaluate_introduction(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("introduction", state["essay"], SystemPrompt.introduction_prompt)
    return {
        "introduction_feedback": response.feedback,
        "introduction_rating": response.rating,
    }


def evaluate_thesis_line(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("thesis_line", state["essay"], SystemPrompt.thesis_line_prompt)
    return {
        "thesis_line_feedback": response.feedback,
        "thesis_line_rating": response.rating,
    }


def evaluate_body_dimensions(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("body_dimensions", state["essay"], SystemPrompt.body_dimensions_prompt)
    return {
        "body_dimensions_feedback": response.feedback,
        "body_dimensions_rating": response.rating,
    }


def evaluate_interlinking_points(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("interlinking_points", state["essay"], SystemPrompt.interlinking_points_prompt)
    return {
        "interlinking_points_feedback": response.feedback,
        "interlinking_points_rating": response.rating,
    }


def evaluate_counter_arguments(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("counter_arguments", state["essay"], SystemPrompt.counter_arguments_prompt)
    return {
        "counter_arguments_feedback": response.feedback,
        "counter_arguments_rating": response.rating,
    }


def evaluate_way_forward(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("way_forward", state["essay"], SystemPrompt.way_forward_prompt)
    return {
        "way_forward_feedback": response.feedback,
        "way_forward_rating": response.rating,
    }


def evaluate_conclusion(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("conclusion", state["essay"], SystemPrompt.conclusion_prompt)
    return {
        "conclusion_feedback": response.feedback,
        "conclusion_rating": response.rating,
    }


def evaluate_writing_style_notes(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("writing_style_notes", state["essay"], SystemPrompt.writing_style_notes_prompt)
    return {
        "writing_style_notes_feedback": response.feedback,
        "writing_style_notes_rating": response.rating,
    }


def evaluate_overall(state: EssayEvolutionState) -> EssayEvolutionState:
    response = _evaluate("overall", state["essay"], SystemPrompt.overall_prompt)
    return {
        "overall_feedback": response.feedback,
        "overall_rating": response.rating,
    }


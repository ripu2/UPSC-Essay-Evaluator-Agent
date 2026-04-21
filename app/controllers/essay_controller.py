from app.agents.graph import build_graph
from app.agents.state import EssayEvolutionState
from app.schema.evalution_schema import (
    EssayEvaluationRequestSchema,
    EssayEvaluationResponseSchema,
)
from fastapi import APIRouter
from app.core.logger import get_logger

logger = get_logger(__name__)
router = APIRouter()


class EssayEvaluationController:
    def __init__(self):
        self.graph = build_graph()

    def evaluate_essay(
        self, essay: EssayEvaluationRequestSchema
    ) -> EssayEvaluationResponseSchema:
        initial_state = EssayEvolutionState(essay=essay.essay, topic=essay.topic)
        try:
            result = self.graph.invoke(initial_state)
            logger.info("Essay evaluation completed successfully")
            return EssayEvaluationResponseSchema(
                topic_feedback=result["topic_feedback"],
                topic_rating=result["topic_rating"],
                keywords_feedback=result["keywords_feedback"],
                keywords_rating=result["keywords_rating"],
                scope_feedback=result["scope_feedback"],
                scope_rating=result["scope_rating"],
                introduction_style_feedback=result["introduction_style_feedback"],
                introduction_style_rating=result["introduction_style_rating"],
                introduction_feedback=result["introduction_feedback"],
                introduction_rating=result["introduction_rating"],
                thesis_line_feedback=result["thesis_line_feedback"],
                thesis_line_rating=result["thesis_line_rating"],
                body_dimensions_feedback=result["body_dimensions_feedback"],
                body_dimensions_rating=result["body_dimensions_rating"],
                interlinking_points_feedback=result["interlinking_points_feedback"],
                interlinking_points_rating=result["interlinking_points_rating"],
                counter_arguments_feedback=result["counter_arguments_feedback"],
                counter_arguments_rating=result["counter_arguments_rating"],
                way_forward_feedback=result["way_forward_feedback"],
                way_forward_rating=result["way_forward_rating"],
                conclusion_feedback=result["conclusion_feedback"],
                conclusion_rating=result["conclusion_rating"],
                writing_style_notes_feedback=result["writing_style_notes_feedback"],
                writing_style_notes_rating=result["writing_style_notes_rating"],
                overall_rating=result["overall_rating"],
                overall_feedback=result["overall_feedback"],
            )
        except Exception as e:
            logger.error("Essay evaluation failed: %s", e)
            raise e

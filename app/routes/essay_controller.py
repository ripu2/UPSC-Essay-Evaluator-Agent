from app.controllers.essay_controller import EssayEvaluationController
from app.schema.evalution_schema import (
    EssayEvaluationRequestSchema,
    EssayEvaluationResponseSchema,
)
from fastapi import APIRouter


router = APIRouter(prefix="/essay", tags=["essay"])


@router.post("/evaluate", response_model=EssayEvaluationResponseSchema)
def evaluate_essay(
    essay: EssayEvaluationRequestSchema,
) -> EssayEvaluationResponseSchema:
    return EssayEvaluationController().evaluate_essay(essay)

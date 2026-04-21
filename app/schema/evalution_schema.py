from pydantic import BaseModel


class EvaluationSchema(BaseModel):
    feedback: str
    rating: int


class EssayEvaluationRequestSchema(BaseModel):
    essay: str
    topic: str


class EssayEvaluationResponseSchema(BaseModel):
    topic_feedback: str
    topic_rating: int
    keywords_feedback: str
    keywords_rating: int
    scope_feedback: str
    scope_rating: int
    introduction_style_feedback: str
    introduction_style_rating: int
    introduction_feedback: str
    introduction_rating: int
    thesis_line_feedback: str
    thesis_line_rating: int
    body_dimensions_feedback: str
    body_dimensions_rating: int
    interlinking_points_feedback: str
    interlinking_points_rating: int
    counter_arguments_feedback: str
    counter_arguments_rating: int
    way_forward_feedback: str
    way_forward_rating: int
    conclusion_feedback: str
    conclusion_rating: int
    writing_style_notes_feedback: str
    writing_style_notes_rating: int
    overall_feedback: str
    overall_rating: int

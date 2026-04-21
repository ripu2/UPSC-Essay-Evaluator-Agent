from app.agents.nodes import (
    evaluate_body_dimensions,
    evaluate_conclusion,
    evaluate_counter_arguments,
    evaluate_interlinking_points,
    evaluate_introduction,
    evaluate_introduction_style,
    evaluate_keywords,
    evaluate_overall,
    evaluate_scope,
    evaluate_thesis_line,
    evaluate_topic_understanding,
    evaluate_way_forward,
    evaluate_writing_style_notes,
)
from app.agents.state import EssayEvolutionState
from app.core.logger import get_logger
from langgraph.graph import StateGraph, START, END

logger = get_logger(__name__)


def build_graph():
    logger.info("Building essay evaluation graph")
    graph = StateGraph(EssayEvolutionState)

    graph.add_node("evaluate_topic_understanding", evaluate_topic_understanding)
    logger.debug("Graph node 'evaluate_topic_understanding' added")

    graph.add_node("evaluate_keywords", evaluate_keywords)
    logger.debug("Graph node 'evaluate_keywords' added")

    graph.add_node("evaluate_scope", evaluate_scope)
    logger.debug("Graph node 'evaluate_scope' added")

    graph.add_node("evaluate_introduction_style", evaluate_introduction_style)
    logger.debug("Graph node 'evaluate_introduction_style' added")

    graph.add_node("evaluate_introduction", evaluate_introduction)
    logger.debug("Graph node 'evaluate_introduction' added")

    graph.add_node("evaluate_thesis_line", evaluate_thesis_line)
    logger.debug("Graph node 'evaluate_thesis_line' added")

    graph.add_node("evaluate_body_dimensions", evaluate_body_dimensions)
    logger.debug("Graph node 'evaluate_body_dimensions' added")

    graph.add_node("evaluate_interlinking_points", evaluate_interlinking_points)
    logger.debug("Graph node 'evaluate_interlinking_points' added")

    graph.add_node("evaluate_counter_arguments", evaluate_counter_arguments)
    logger.debug("Graph node 'evaluate_counter_arguments' added")

    graph.add_node("evaluate_way_forward", evaluate_way_forward)
    logger.debug("Graph node 'evaluate_way_forward' added")

    graph.add_node("evaluate_conclusion", evaluate_conclusion)
    logger.debug("Graph node 'evaluate_conclusion' added")

    graph.add_node("evaluate_writing_style_notes", evaluate_writing_style_notes)
    logger.debug("Graph node 'evaluate_writing_style_notes' added")

    graph.add_node("evaluate_overall", evaluate_overall)
    logger.debug("Graph node 'evaluate_overall' added")


    graph.add_edge(START, "evaluate_topic_understanding")
    logger.debug("Graph Parallel edge 'START -> evaluate_topic_understanding' added")
    graph.add_edge(START, "evaluate_keywords")
    logger.debug("Graph Parallel edge 'START -> evaluate_keywords' added")
    graph.add_edge(START, "evaluate_scope")
    logger.debug("Graph Parallel edge 'START -> evaluate_scope' added")
    graph.add_edge(START, "evaluate_introduction_style")
    logger.debug("Graph Parallel edge 'START -> evaluate_introduction_style' added")
    graph.add_edge(START, "evaluate_introduction")
    logger.debug("Graph Parallel edge 'START -> evaluate_introduction' added")
    graph.add_edge(START, "evaluate_thesis_line")
    logger.debug("Graph Parallel edge 'START -> evaluate_thesis_line' added")
    graph.add_edge(START, "evaluate_body_dimensions")
    logger.debug("Graph Parallel edge 'START -> evaluate_body_dimensions' added")
    graph.add_edge(START, "evaluate_interlinking_points")
    logger.debug("Graph Parallel edge 'START -> evaluate_interlinking_points' added")
    graph.add_edge(START, "evaluate_counter_arguments")
    logger.debug("Graph Parallel edge 'START -> evaluate_counter_arguments' added")
    graph.add_edge(START, "evaluate_way_forward")
    logger.debug("Graph Parallel edge 'START -> evaluate_way_forward' added")
    graph.add_edge(START, "evaluate_conclusion")
    logger.debug("Graph Parallel edge 'START -> evaluate_conclusion' added")
    graph.add_edge(START, "evaluate_writing_style_notes")
    logger.debug("Graph Parallel edge 'START -> evaluate_writing_style_notes' added")
    graph.add_edge(START, "evaluate_overall")
    logger.debug("Graph Parallel edge 'START -> evaluate_overall' added")



    graph.add_edge("evaluate_topic_understanding", END)
    logger.debug("Graph Parallel edge 'evaluate_topic_understanding -> END' added")
    graph.add_edge("evaluate_keywords", END)
    logger.debug("Graph Parallel edge 'evaluate_keywords -> END' added")
    graph.add_edge("evaluate_scope", END)
    logger.debug("Graph Parallel edge 'evaluate_scope -> END' added")
    graph.add_edge("evaluate_introduction_style", END)
    logger.debug("Graph Parallel edge 'evaluate_introduction_style -> END' added")
    graph.add_edge("evaluate_introduction", END)
    logger.debug("Graph Parallel edge 'evaluate_introduction -> END' added")
    graph.add_edge("evaluate_thesis_line", END)
    logger.debug("Graph Parallel edge 'evaluate_thesis_line -> END' added")
    graph.add_edge("evaluate_body_dimensions", END)
    logger.debug("Graph Parallel edge 'evaluate_body_dimensions -> END' added")
    graph.add_edge("evaluate_interlinking_points", END)
    logger.debug("Graph Parallel edge 'evaluate_interlinking_points -> END' added")
    graph.add_edge("evaluate_counter_arguments", END)
    logger.debug("Graph Parallel edge 'evaluate_counter_arguments -> END' added")
    graph.add_edge("evaluate_way_forward", END)
    logger.debug("Graph Parallel edge 'evaluate_way_forward -> END' added")
    graph.add_edge("evaluate_conclusion", END)
    logger.debug("Graph Parallel edge 'evaluate_conclusion -> END' added")
    graph.add_edge("evaluate_writing_style_notes", END)
    logger.debug("Graph Parallel edge 'evaluate_writing_style_notes -> END' added")
    graph.add_edge("evaluate_overall", END)
    logger.debug("Graph Parallel edge 'evaluate_overall -> END' added")


    compiled_graph = graph.compile()
    logger.info(
        "Agent graph compiled | nodes=[evaluate_topic_understanding, evaluate_keywords, evaluate_scope, evaluate_introduction_style, evaluate_introduction, evaluate_thesis_line, evaluate_body_dimensions, evaluate_interlinking_points, evaluate_counter_arguments, evaluate_way_forward, evaluate_conclusion, evaluate_writing_style_notes, evaluate_overall ] | "
        "flow: START -> evaluate_topic_understanding -> evaluate_keywords -> evaluate_scope -> evaluate_introduction_style -> evaluate_introduction -> evaluate_thesis_line -> evaluate_body_dimensions -> evaluate_interlinking_points -> evaluate_counter_arguments -> evaluate_way_forward -> evaluate_conclusion -> evaluate_writing_style_notes -> evaluate_overall -> END"
    )

    return compiled_graph

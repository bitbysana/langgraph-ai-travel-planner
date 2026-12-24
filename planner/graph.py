from langgraph.graph import END, START, StateGraph

from .state import PlannerState
from .nodes import input_city, input_interests, create_itinerary


def build_graph():
    workflow = StateGraph(PlannerState)

    workflow.add_node("input_city", input_city)
    workflow.add_node("input_interests", input_interests)
    workflow.add_node("create_itinerary", create_itinerary)

    workflow.add_edge(START, "input_city")
    workflow.add_edge("input_city", "input_interests")
    workflow.add_edge("input_interests", "create_itinerary")
    workflow.add_edge("create_itinerary", END)

    return workflow.compile()


graph = build_graph()

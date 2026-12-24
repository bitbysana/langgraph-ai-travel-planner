from langchain_core.messages import AIMessage, HumanMessage

from .llm import get_llm
from .state import PlannerState
from .prompts import ITINERARY_PROMPT


def input_city(state: PlannerState) -> dict:
    city = state["city"].strip()

    if not city:
        raise ValueError("Please enter a city.")

    return {"city": city, "messages": [HumanMessage(content=city)]}


def input_interests(state: PlannerState) -> dict:
    interests = [interest.strip() for interest in state["interests"] if interest.strip()]

    if not interests:
        raise ValueError("Please enter at least one interest.")

    return {"interests": interests, "messages": [HumanMessage(content=", ".join(interests))]}


def create_itinerary(state: PlannerState) -> dict:
    prompt = ITINERARY_PROMPT.format_messages(
        city=state["city"],
        interests=", ".join(state["interests"]),
    )
    response = get_llm().invoke(prompt)

    return {"itinerary": response.content, "messages": [AIMessage(content=response.content)]}

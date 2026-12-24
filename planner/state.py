from typing import TypedDict, Annotated

from langgraph.graph.message import add_messages
from langchain_core.messages import AnyMessage


class PlannerState(TypedDict):
    city: str
    itinerary: str
    interests: list[str]
    messages: Annotated[list[AnyMessage], add_messages]

from .graph import graph


def plan_trip(city: str, interests: str) -> str:
    result = graph.invoke(
        {
            "city": city,
            "messages": [],
            "itinerary": "",
            "interests": interests.split(","),
        }
    )

    return result["itinerary"]

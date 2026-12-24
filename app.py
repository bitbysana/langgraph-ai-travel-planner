import logging
import gradio as gr

from planner import plan_trip

logger = logging.getLogger(__name__)


def travel_planner(city: str, interests: str) -> str:
    try:
        return plan_trip(city, interests)
    except ValueError as error:
        raise gr.Error(str(error))
    except Exception:
        logger.exception("The itinerary could not be created")
        raise gr.Error("The itinerary could not be created. Check your GROQ_API_KEY and try again.")


interface = gr.Interface(
    fn=travel_planner,
    inputs=[
        gr.Textbox(label="City", placeholder="Lahore"),
        gr.Textbox(label="Interests (comma-separated)", placeholder="food, history, parks"),
    ],
    outputs=gr.Markdown(label="Itinerary"),
    title="AI Travel Planner",
    description="Enter a city and your interests to get a personalised day trip itinerary.",
    flagging_mode="never",
)

if __name__ == "__main__":
    interface.launch()

import unittest
from unittest.mock import patch
from langchain_core.messages import AIMessage

from planner import plan_trip


class FakeLLM:
    def __init__(self):
        self.prompt = None

    def invoke(self, prompt):
        self.prompt = prompt
        return AIMessage(content="- 9:00 Visit the old city")


class PlannerTests(unittest.TestCase):
    def test_itinerary_uses_city_and_interests(self):
        llm = FakeLLM()

        with patch("planner.nodes.get_llm", return_value=llm):
            itinerary = plan_trip(" Lahore ", "food, history, ")

        self.assertEqual(itinerary, "- 9:00 Visit the old city")
        self.assertIn("Lahore", llm.prompt[0].content)
        self.assertIn("food, history.", llm.prompt[0].content)

    def test_city_is_required(self):
        with self.assertRaisesRegex(ValueError, "city"):
            plan_trip("  ", "food")

    def test_interests_are_required(self):
        with self.assertRaisesRegex(ValueError, "interest"):
            plan_trip("Lahore", " , ")


if __name__ == "__main__":
    unittest.main()

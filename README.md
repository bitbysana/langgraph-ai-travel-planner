# LangGraph AI Travel Planner

A travel assistant that turns a city and a list of interests into a day trip itinerary. The steps run as a LangGraph workflow, a Groq-hosted Llama 3.3 model writes the plan, and Gradio provides the web page.

## Workflow

```text
input_city -> input_interests -> create_itinerary
```

Each step reads the shared planner state, checks its own input and passes the result on.

## Tech stack

- LangGraph and LangChain
- Groq (Llama 3.3 70B)
- Gradio
- Python 3.10 or newer

## Project structure

```text
app.py               Gradio interface
tests.py             Workflow tests with a fake model
planner/
  graph.py           Workflow definition
  nodes.py           Workflow steps
  state.py           Shared state
  prompts.py         Itinerary prompt
  llm.py             Groq client
  service.py         plan_trip entry point
```

## Run it

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python app.py
```

Set `GROQ_API_KEY` in `.env` first. You can create a key at [console.groq.com](https://console.groq.com/keys).

## Tests

```bash
python tests.py
```

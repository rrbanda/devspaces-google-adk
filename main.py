"""Google ADK Agent - Starter Template"""

from google.adk.agents import Agent
from google.adk.tools import FunctionTool


def get_weather(city: str) -> str:
    """Get current weather for a city."""
    return f"The weather in {city} is 72°F and sunny."


def search_docs(query: str) -> str:
    """Search internal documentation."""
    return f"Found 3 results for '{query}' in internal docs."


weather_tool = FunctionTool(func=get_weather)
search_tool = FunctionTool(func=search_docs)

root_agent = Agent(
    name="assistant",
    model="gemini-2.0-flash",
    description="A helpful assistant that can check weather and search docs.",
    instruction="You are a helpful assistant. Use tools when needed.",
    tools=[weather_tool, search_tool],
)

if __name__ == "__main__":
    print("Google ADK Agent ready. Configure ADK_API_KEY to run.")
    print(f"Agent: {root_agent.name}")
    print(f"Tools: {[t.name for t in root_agent.tools]}")

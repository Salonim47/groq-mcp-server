import uuid
import asyncio
from mcp.server.mcpserver import Context
from mcp.server import MCPServer

# Create the MCP server
mcp = MCPServer("MyFirstMCPServer")


# Tool 1: Greet
@mcp.tool()
def greet(name: str) -> str:
    """Greet a person by name."""
    return f"Hello, {name}!"


# Tool 2: Add
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b

# Storage for study plans (temporary in-memory storage)
study_plans = {}


# Tool 3: Create a Study Plan
@mcp.tool()
def create_study_plan(topic: str) -> dict:
    """Create a study plan and return its unique plan_id handle."""

    plan_id = str(uuid.uuid4())

    study_plans[plan_id] = {
        "topic": topic,
        "tasks": []
    }

    return {"plan_id": plan_id}


# Tool 4: Add a Task to a Study Plan
@mcp.tool()
def add_study_task(plan_id: str, task: str) -> str:
    """Add a task to an existing study plan using its plan_id."""

    plan = study_plans.get(plan_id)

    if plan is None:
        return (
            "Study plan not found. "
            "Please create a study plan first and use its plan_id."
        )

    plan["tasks"].append(task)

    return (
        f"Successfully added '{task}' to the study plan "
        f"'{plan['topic']}'. "
        f"Current tasks: {', '.join(plan['tasks'])}"
    )


# Resource: Spring Workshop Agenda
@mcp.resource(
    "agenda://spring-workshop",
    mime_type="text/markdown"
)
def spring_workshop_agenda() -> str:
    """Return the agenda for the spring workshop."""

    return """
# Spring Workshop Agenda

## Morning Session
9:00 AM - 10:00 AM: Introduction to AI
10:30 AM - 12:00 PM: Building MCP Servers

## Afternoon Session
1:00 PM - 2:30 PM: AI Agents Workshop
3:00 PM - 4:00 PM: Questions and Discussion
"""


# Prompt: Explain a Topic
@mcp.prompt()
def explain_topic(topic: str) -> str:
    """Explain a technical topic in simple language with examples."""

    return (
        f"Explain {topic} in simple, beginner-friendly language. "
        "Break the explanation into clear steps. "
        "Define important terms and provide a practical example. "
        "End with a short summary."
    )

# Tool: Process Items with Progress Updates
@mcp.tool()
async def process_demo_items(item_count: int, ctx: Context) -> str:
    """Process demo items and report progress after each item."""

    if item_count < 1 or item_count > 10:
        return "Please enter a number between 1 and 10."

    for completed in range(1, item_count + 1):

        # Simulate a task that takes some time
        await asyncio.sleep(1)

        # Report progress to the MCP client
        await ctx.report_progress(
            completed,
            total=item_count,
            message=f"Processed item {completed} of {item_count}"
        )

    return f"Successfully processed {item_count} items."

# Start the server using Streamable HTTP
if __name__ == "__main__":
    mcp.run(transport="streamable-http")
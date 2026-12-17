from agno.agent import Agent

from agno.models.groq import Groq
from agno.models.google import Gemini
from agno.team import Team

from dotenv import load_dotenv

load_dotenv()

eng_agent = Agent(
    name="English Agent",
    role="You answer questions in English",
    tools=[],
)
chi_agent = Agent(
    name="Chinese Agent",
    role="You answer questions in Chinese",
    tools=[],
)
hindi_agent = Agent(
    name="Hindi Agent",
    role="You answer questions in Hindi",
    tools=[],
)

team_leader = Team(
    name="Answer & Translation Team",
    members=[eng_agent, chi_agent, hindi_agent],
    model=Groq(id="qwen/qwen3.8-27b"),
    markdown=True,
    show_members_responses=True,
    
)


if __name__ == "__main__":
    team_leader.print_response("What is the capital of india?")
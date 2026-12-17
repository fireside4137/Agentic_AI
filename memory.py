from agno.agent import Agent

from agno.models.groq import Groq
from agno.models.google import Gemini
from agno.db.sqlite import SqliteDb
from rich.pretty import pprint

from dotenv import load_dotenv

load_dotenv()

db = SqliteDb(db_file="agno.db")

def build_agent():
    agent =  Agent(
        db=db,
        model=Groq(id="qwen/qwen3.8-27b"),
        markdown=True, #formatted output
        add_history_to_context=True,
        update_memory_on_run=True
    )

    return agent

agent = build_agent()

if __name__ == "__main__":
    user_id = "rahul@gmail.com"
    agent.print_response("Share the NVDA stock price in INR and show the current exchange rate.", user_id=user_id)
    agent.print_response("Should I buy it?", user_id=user_id)

    memories = agent.get_user_memories(
        user_id=user_id
    )

    print("MEMORIES: ")
    pprint(memories)
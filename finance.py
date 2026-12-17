from agno.agent import Agent

from agno.models.groq import Groq
from agno.models.google import Gemini

from agno.tools.websearch import WebSearchTools
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.yfinance import YFinanceTools
# from agno.tools.file import FileTools



from dotenv import load_dotenv

load_dotenv()

def build_agent():
    agent =  Agent(
        model=Groq(id="qwen/qwen3.8-27b"),
        tools=[WebSearchTools(), YFinanceTools(), DuckDuckGoTools()],
        markdown=True, #formatted output
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",
        instructions=["Use the given tools whenever possible. Format your response using markdown and use tables to display data where possible."],
        add_datetime_to_context = True,
        debug_mode = True
    )

    return agent

groq_agent = build_agent()

if __name__ == "__main__":
    groq_agent.print_response("Share the NVDA stock price in INR and show the current exchange rate.")
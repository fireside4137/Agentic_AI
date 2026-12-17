from agno.agent import Agent

from agno.models.groq import Groq
from agno.models.google import Gemini

from agno.tools.websearch import WebSearchTools
from agno.tools.firecrawl import FirecrawlTools
from agno.tools.eleven_labs import ElevenLabsTools
# from agno.tools.file import FileTools



from dotenv import load_dotenv

load_dotenv()

def build_agent():
    agent =  Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[WebSearchTools(), FirecrawlTools(), ElevenLabsTools(
            voice_id="21m00Tcm4TlvDq8ikWAM",
            model_id="eleven_multilingual_v2",
            target_directory="."
        )],
        markdown=True, #formatted output
        instructions = "You are an expert music producer and composer.",
        add_datetime_to_context = True
    )

    return agent

groq_agent = build_agent()

if __name__ == "__main__":
    groq_agent.print_response("generate a cheerful audio music sequence of 15 seconds, and store it in an audio file in the project root directory.")
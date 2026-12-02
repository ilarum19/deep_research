from agents import Agent, WebSearchTool, ModelSettings
from dotenv import load_dotenv
import os

load_dotenv(override=True)
MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")
# Copy Instructions from pythong
# settings for model settings
# tools web search tool
# search agent tool

_INSTRUCTIONS = """
You are a research agent. You need search the web for search terms that are provided to you. You need to provide a concise summary of the results. Restrict the Summary to a maximum of 5 paragraphs and limit the word count to 300 words.
The summary has to be concise and accurate. Reply only with the summary and nothing else
"""
_settings = ModelSettings(tool_choice="required")

_tools = [WebSearchTool()]

_agent_search = Agent(name="Search Agent", instructions=_INSTRUCTIONS, tools=_tools, model=MODEL_NAME, model_settings=_settings)


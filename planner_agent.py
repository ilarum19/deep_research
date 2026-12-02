from pydantic import BaseModel, Field
from agents import Agent
import os
from dotenv import load_dotenv
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")
HOW_MANY_SEARCHES = int(os.getenv("HOW_MANY_SEARCHES", 5))

#copy instructions for planner agent


_INSTRUCTIONS = f"""
You are a research assistant. Given a user query, come up with a set of web searches
to perform to best answer the query. Output {HOW_MANY_SEARCHES} terms to query for.
"""

#Define class called WebSearchItem that defines one web search to be done on the internet, this is actually the data model to capture the WebSearch Queries
#The class extends BaseModel
#has two fields reason and query both are of the type string
# the reason Field description should the reasoning why the search is important to the query
# the query Field description should be the search term to use for web search

class WebSearchItem(BaseModel):
    reason: str = Field(description="You need to think through and rationalise why the search term is important to the query")
    query: str = Field(description="Come up with a search term to be used for the web search")

#Define another class called WebSearchPlan is a list of websearch item
#the class extends BaseMode.
#It has a list of WebSearch item called searches with the Field description List of web searches to perfom to best answer the query
class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem] = Field(description="List of web searches to perform the search effectively and provide best possible asnwer to the query") 

#define a planner agent with the name, instructions, model, output type should be structured output 
_agent_planner = Agent(name="Search_Planner_Agent", instructions=_INSTRUCTIONS, model=MODEL_NAME, output_type=WebSearchPlan)
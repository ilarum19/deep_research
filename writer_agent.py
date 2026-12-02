from pydantic import BaseModel, Field
from agents import Agent
from dotenv import load_dotenv
import os

load_dotenv(override=True)
MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

#Define instructions """  as senior researcher write report, proginal query, some research, generate what? final output format markdown, other details, min max page, total word count?
_INSTRUCTIONS = """
You are senior researcher with more than 20 years of experience in the field of AI. You are to draft a comprehensive report based on the original query provided
You need to perform research to come up with the comprehensive report. The final output should be formatted as a markdown. The report should be factual and original
with academic rigour and yet add a flavour that is applicable to any body in the private sector trying to implement on the topic of the original query.
The report should be between 5 - 10 pages, should inlude executive summary and the total word count should be a maximum of 1000 words
"""

#Create a Class called ReportData extends BaseModel
#Field short_summary type string
#field markdown_report type string
#followup questions list[]str] 
#dont forget field description for each of the variables
class ReportData(BaseModel):
    short_summary: str = Field(description="Provide a short summary of the key findings in no more than 5 sentences")
    markdown_report: str = Field(description="The final report")
    followup_questons: list[str] = Field(description="Suggest topics for further deep dive and research")

#Create a writer agent passing the name, instructions, model, and outputtype
_agent_writer = Agent(name="Writer_Agent", instructions=_INSTRUCTIONS, model=MODEL_NAME, output_type=ReportData)

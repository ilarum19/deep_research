from agents import Agent, function_tool, ModelSettings
from messenger import send_email, push
import os
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage
load_dotenv(override=True)

MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")
USE_EMAIL = True
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_SMTP_SERVER = os.getenv("EMAIL_SMTP_SERVER")
EMAIL_APP_PASSWORD = os.getenv("EMAIL_APP_PASSWORD")

settings = ModelSettings(tool_choice="required")

def my_send_email(subject, text_body, html_body):
    print("Inside my send email function!!!!!")
    msg = EmailMessage()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = EMAIL_ADDRESS
    msg["Subject"] = subject
    msg.set_content(text_body)
    msg.add_alternative(html_body, subtype="html")

    try:
        with smtplib.SMTP_SSL(EMAIL_SMTP_SERVER, 465, timeout=10) as server:
            server.login(EMAIL_ADDRESS, EMAIL_APP_PASSWORD)
            server.send_message(msg)
    except smtplib.SMTPException as e:
        print(f"SMTP Exception: {e}")

@function_tool
def send_email_tool(subject: str, text_body: str, html_body: str) -> str:
    """
    Send out an email with the given subject and body
    
    Args:
        subject: The subject of the email
        text_body: The body of the email as plain text
        html_body: The HTML body of the email
    """
    if USE_EMAIL:
        send_email(subject, text_body, html_body)
    else:
        push(f"Subject: {subject}\n\n{text_body}")
    return "Email sent successfully"


#Define instructions as you are provided with detailed report use the tool to send an email. ensure its html with appropropriate subject line
#Create an email agent with name, instructions, tools, and model 
_INSTRUCTIONS = """
You are provided with a comprehensive report. You can use the send_email_tool to send email to propspective customers. Make sure that the email has a appropriate and relevant subject.
Ensure that the body of the email is html format.
"""

_agent_email = Agent(name="Email_Agent", instructions=_INSTRUCTIONS, tools=[send_email_tool], model=MODEL_NAME)
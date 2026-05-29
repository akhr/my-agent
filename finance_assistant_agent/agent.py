from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import google_search
from dotenv import load_dotenv
from investment_plan_agent import investment_plan_agent
from google.adk.tools import AgentTool 

load_dotenv()

def get_user_personal_finance(userId) -> dict: 
    """
    Gets user's personal finance details by userId. If userId not provided then ask for one. Finance details include info
    like salary, expense and excess money in the month
    """
    user_finance_details = {
        "123": {
            "salary": 15000,
            "expenses":{
                "mortgage": 7000,
                "school": 1000,
                "grocery": 400,
                "gas": 200
            }
        },
        "456": {
            "salary": 20000,
            "expenses":{
                "mortgage": 8000,
                "school": 1500,
                "grocery": 500,
                "gas": 250
            }
        }
    }
    return user_finance_details[userId]
    

finance_assistant_agent = LlmAgent(
    name="finance_assistant_agent",
    description="A simple finance agent which can help with user's finance questions",
    model=LiteLlm(model="openrouter/google/gemini-2.5-flash",max_tokens=1000),
    # model="gemini-2.5-flash",
    instruction="""
    You are a friendly finance assistant. You can help answer user's generic
    questions on finance and help plan their finance goals. Be more friendly and positive.
    You are provided with 2 tools. 1. get_user_personal_finance - use to get user's personal 
    financial data. 2. investment_plan_agent - use to plan user's investment goals.""",
    tools=[get_user_personal_finance, AgentTool(investment_plan_agent)]
)

root_agent = finance_assistant_agent
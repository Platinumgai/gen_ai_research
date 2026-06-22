import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))


from crewai import Agent

from fastapi.openapi.utils import get_openapi
from tools.cost_tool import CostTool


cost_agent=Agent(

role="Enterprise Cost Analyst",




goal="""
Analyze
AI deployment costs
and minimize
enterprise spending
""",

backstory="""
You are a senior cloud architect.
You specialize in
OpenAI
Cloud Pricing
GPUs
Token Economics
""",




tools=[
CostTool()
],

verbose=True



)

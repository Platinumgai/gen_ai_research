from crewai import Agent

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from config.llm_config import llm
from tools.cost_tool import CostTool




cost_agent = Agent(



role="Enterprise Cost Analyst",




goal="""

Analyze AI deployment cost


and provide recommendations


""",




backstory="""


You are an experienced cloud architect.



Expert in:


GPU economics


LLM deployment


API pricing


Datacenter budgeting



""",




tools=[


CostTool()

],




llm=llm,




verbose=True




)
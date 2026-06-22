import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from crewai.tools import BaseTool

from agents.sustainability_agent import SustainabilityAgent

class SustainabilityTool(BaseTool):



    name:str="Sustainability Tool"



    description:str="""
    Calculates sustainability score
    """




    def _run(

            self,

            hardware_name

    ):



        agent=SustainabilityAgent()



        result=agent.calculate_score(

                hardware_name

        )



        return str(result)

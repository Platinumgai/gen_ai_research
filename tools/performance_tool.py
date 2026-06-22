import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from crewai.tools import BaseTool


from agents.performance_agent import PerformanceAgent




class PerformanceTool(BaseTool):



    name:str="Performance Tool"



    description:str="""
    Calculates benchmark score
    """




    def _run(

            self,

            model_name

    ):



        agent=PerformanceAgent()



        result=agent.calculate_score(

                model_name

        )




        return str(result)

import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from crewai.tools import BaseTool

from agents.cost_agent import CostAgent


class CostTool(BaseTool):


    name:str="Cost Tool"


    description:str="""
    Calculates deployment costs
    """


    def _run(

            self,

            industry,

            use_case,

            model_name,

            hardware_name

    ):



        agent=CostAgent()



        result=agent.calculate_score(


                industry,

                use_case,

                model_name,

                hardware_name


        )


        return str(result)
    


if __name__ == "__main__":


    tool = CostTool()


    result = tool._run(

        "Healthcare",

        "Medical Diagnosis Assistant",

        "OpenAI: GPT-4o-mini",

        "H100 NVL"

    )


    print(result)


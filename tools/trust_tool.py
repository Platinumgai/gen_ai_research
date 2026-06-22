import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from agents.trust_agent import TrustAgent


class TrustTool:



    def run(

            self,

            industry,

            use_case

    ):



        agent=TrustAgent()



        result=agent.calculate_score(



                industry,

                use_case


        )



        return result


from agents.trust_agent import TrustAgent
from agents.sustainability_agent import SustainabilityAgent


class RADSAgent:

    def __init__(self):

        self.trust_agent = TrustAgent()

        self.sustainability_agent = SustainabilityAgent()

    def calculate_rads(

        self,

        industry,

        use_case,

        deployment_plan

    ):

        # Cost Score
        prompt_price = deployment_plan["prompt_price"]

        cost_score = max(

            0,

            100 - prompt_price * 20

        )

        # Performance Score
        performance_score = deployment_plan["leaderboard_score"] * 2

        if performance_score > 100:

            performance_score = 100

        # Trust Score
        trust_score = self.trust_agent.calculate_score(
            industry,
            use_case
        )

        # Sustainability Score
        sustainability_score = self.sustainability_agent.calculate_score(
            deployment_plan["hardware_name"]
        )

        # Final RADS
        rads = (

            0.25 * cost_score +

            0.25 * trust_score +

            0.25 * performance_score +

            0.25 * sustainability_score

        )

        return {

            "model": deployment_plan["model_name"],

            "hardware": deployment_plan["hardware_name"],

            "cost_score": round(cost_score, 2),

            "performance_score": round(performance_score, 2),

            "trust_score": round(trust_score, 2),

            "sustainability_score": round(sustainability_score, 2),

            "RADS": round(rads, 2)

        }
from optimizer.deployment_optimizer import DeploymentOptimizer
from optimizer.deployment_ranker import DeploymentRanker
from reasoning.decision_engine import DecisionEngine


class ManagerAgent:

    def __init__(self):

        self.optimizer = DeploymentOptimizer()

        self.ranker = DeploymentRanker()

        self.decision_engine = DecisionEngine()

    def analyze(

        self,

        industry,

        use_case,

        top_k=5

    ):

        print("=" * 70)
        print("STEP 1 : Evaluating Candidate Deployments")
        print("=" * 70)

        deployments = self.optimizer.evaluate(

            industry,

            use_case

        )

        print(f"Total Evaluated Deployments : {len(deployments)}")

        print()

        print("=" * 70)
        print("STEP 2 : Ranking Deployments")
        print("=" * 70)

        ranked = self.ranker.rank(

            deployments,

            top_k

        )

        final_report = []

        print()

        print("=" * 70)
        print("STEP 3 : Generating AI Recommendation")
        print("=" * 70)

        for index, deployment in enumerate(ranked):

            explanation = self.decision_engine.explain(

                deployment

            )

            final_report.append(

                {

                    "Rank": index + 1,

                    "Model": deployment["model_name"],

                    "Hardware": deployment["hardware_name"],

                    "Cost Score": deployment["cost_score"],

                    "Trust Score": deployment["trust_score"],

                    "Performance Score": deployment["performance_score"],

                    "Sustainability Score": deployment["sustainability_score"],

                    "RADS Score": deployment["RADS"],

                    "Recommendation": explanation

                }

            )

        return final_report
from knowledge.candidate_selector import CandidateSelector

from intelligence.deployment_reasoner import DeploymentReasoner

from optimizer.deployment_optimizer import DeploymentOptimizer

from reasoning.decision_engine import DecisionEngine

from manager.manager_agent import ManagerAgent


class OrchestratorAgent:

    def __init__(self):

        self.selector = CandidateSelector()

        self.reasoner = DeploymentReasoner()

        self.optimizer = DeploymentOptimizer()

        self.decision = DecisionEngine()

        self.manager = ManagerAgent()

    def execute(

        self,

        industry,

        use_case,

        objective="balanced"

    ):

        print("\n==============================")

        print("STEP 1 : Candidate Selection")

        print("==============================")

        candidates = self.selector.select_candidates(

            top_percent=10,

            max_prompt_price=1

        )

        print("Candidates Selected :", len(candidates))

        print("\n==============================")

        print("STEP 2 : Deployment Reasoning")

        print("==============================")

        plans = self.reasoner.reason(candidates)

        print("Deployment Plans :", len(plans))

        print("\n==============================")

        print("STEP 3 : Optimization")

        print("==============================")

        optimized = self.optimizer.optimize(plans)

        print("Optimized Deployments :", len(optimized))

        print("\n==============================")

        print("STEP 4 : Decision")

        print("==============================")

        best = self.decision.select_best(

            optimized,

            objective

        )

        print("\n==============================")

        print("STEP 5 : Final Report")

        print("==============================")

        report = self.manager.generate_report(

            industry,

            use_case,

            best

        )

        return report
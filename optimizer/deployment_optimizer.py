from optimizer.deployment_generator import DeploymentGenerator

from agents.rads_agent import RADSAgent


class DeploymentOptimizer:

    def __init__(self):

        self.generator = DeploymentGenerator()

        self.rads = RADSAgent()

    def evaluate(

        self,

        industry,

        use_case

    ):

        deployments = self.generator.generate_deployments()

        results = []

        for deployment in deployments:

            model = deployment["model_name"]

            hardware = deployment["hardware_name"]

            try:

                score = self.rads.calculate_rads(

                    industry,

                    use_case,

                    model,

                    hardware

                )

                results.append(

                    {

                        "model_name": model,

                        "hardware_name": hardware,

                        "cost_score": score["cost_score"],

                        "trust_score": score["trust_score"],

                        "performance_score": score["performance_score"],

                        "sustainability_score": score["sustainability_score"],

                        "RADS": score["RADS"]

                    }

                )

            except Exception as e:

                print(

                    f"Skipped {model} + {hardware}"

                )

                print(e)

        return results
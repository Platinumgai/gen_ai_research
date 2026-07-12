from knowledge.hardware_registry import HardwareRegistry


class DeploymentPlanner:

    def __init__(self):

        self.hardware_registry = HardwareRegistry()

    def create_plan(

        self,

        candidate_models,

        deployment_category="Cloud"

    ):

        plans = []

        hardware_list = self.hardware_registry.get_by_deployment(
            deployment_category
        )

        if len(hardware_list) == 0:

            hardware_list = self.hardware_registry.get_all_hardware()

        for model in candidate_models:

            # Simple strategy:
            # choose hardware with highest memory

            best_hardware = max(

                hardware_list.values(),

                key=lambda x: x["memory_gb"]

            )

            plan = {

                "model_name": model["original_name"],

                "canonical_name": model["canonical_name"],

                "provider": model["provider"],

                "leaderboard_score": model["leaderboard_score"],

                "prompt_price": model["prompt_price"],

                "context_length": model["context_length"],

                "hardware_name": best_hardware["hardware_name"],

                "hardware_type": best_hardware["hardware_type"],

                "manufacturer": best_hardware["manufacturer"],

                "memory_gb": best_hardware["memory_gb"],

                "power_watts": best_hardware["power_watts"],

                "deployment_category": best_hardware["deployment_category"]

            }

            plans.append(plan)

        return plans
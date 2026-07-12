from knowledge.cost_registry import CostRegistry
from knowledge.performance_registry import PerformanceRegistry


class CandidateSelector:

    def __init__(self):

        self.cost_registry = CostRegistry()

        self.performance_registry = PerformanceRegistry()

    def select_candidates(

        self,

        top_percent=10,

        max_prompt_price=1.0

    ):

        # Top performance models
        performance_models = self.performance_registry.get_top_models(
            top_percent
        )

        # Cheap models
        cost_models = self.cost_registry.get_low_cost_models(
            max_prompt_price
        )

        selected = []

        # Convert cheap model names into a set
        cost_model_names = set(cost_models.keys())

        # Match using canonical names
        for model in performance_models:

            canonical_name = model["canonical_name"]

            if canonical_name in cost_model_names:

                merged = {

                    **model,

                    **cost_models[canonical_name]

                }

                selected.append(merged)

        return selected
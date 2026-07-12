import os
import pandas as pd

from knowledge.alias_normalizer import AliasNormalizer


class PerformanceRegistry:

    def __init__(self):

        self.normalizer = AliasNormalizer()

        self.registry = {}

        base_path = os.path.dirname(__file__)

        self.df = pd.read_csv(

            os.path.join(

                base_path,

                "..",

                "datasets",

                "performance_dataset.csv"

            )

        )

        self.build_registry()

    def build_registry(self):

        for _, row in self.df.iterrows():

            model = self.normalizer.normalize(

                row["model_name"]

            )

            self.registry[model] = {

                "original_name": row["model_name"],

                "canonical_name": model,

                "provider": row["provider"],

                "leaderboard_score": row["leaderboard_score"],

                "mmlu": row["mmlu"],

                "gpqa": row["gpqa"],

                "math": row["math"],

                "ifeval": row["ifeval"],

                "parameters_billion": row["parameters_billion"],

                "architecture": row["architecture"],

                "moe": row["moe"],

                "co2_cost": row["co2_cost"],

                "model_type": row["model_type"]

            }

    def get_model(self, model_name):

        model = self.normalizer.normalize(model_name)

        return self.registry.get(model)

    def get_all_models(self):

        return self.registry

    def get_top_models(self, top_percent=10):
    
        # Convert registry dictionary to list
        models = list(self.registry.values())

        # Sort by leaderboard score
        models.sort(
            key=lambda x: x["leaderboard_score"],
            reverse=True
        )

        # Calculate number of models
        top_count = max(1, int(len(models) * top_percent / 100))

        return models[:top_count]
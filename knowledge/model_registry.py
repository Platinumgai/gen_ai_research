import os
import pandas as pd

from knowledge.alias_normalizer import AliasNormalizer


class ModelRegistry:

    def __init__(self):

        base_path = os.path.dirname(__file__)

        self.cost_df = pd.read_csv(

            os.path.join(

                base_path,

                "..",

                "datasets",

                "cost_dataset.csv"

            )

        )

        self.performance_df = pd.read_csv(

            os.path.join(

                base_path,

                "..",

                "datasets",

                "performance_dataset.csv"

            )

        )

        self.normalizer = AliasNormalizer()

        self.registry = {}

        self.build_registry()

    def build_registry(self):

        # ---------------- COST DATASET ---------------- #

        for _, row in self.cost_df.iterrows():

            canonical_name = self.normalizer.normalize(

                row["name"]

            )

            if canonical_name not in self.registry:

                self.registry[canonical_name] = {}

            self.registry[canonical_name]["canonical_name"] = canonical_name

            self.registry[canonical_name]["provider"] = row["vendor"]

            self.registry[canonical_name]["prompt_price"] = row["prompt_price_per_1m_tokens"]

            self.registry[canonical_name]["completion_price"] = row["completion_price_per_1m_tokens"]

            self.registry[canonical_name]["context_length"] = row["context_length"]

            self.registry[canonical_name]["architecture"] = row["architecture_modality"]

            self.registry[canonical_name]["input_modalities"] = row["input_modalities"]

            self.registry[canonical_name]["output_modalities"] = row["output_modalities"]

        # ---------------- PERFORMANCE DATASET ---------------- #

        for _, row in self.performance_df.iterrows():

            canonical_name = self.normalizer.normalize(

                row["model_name"]

            )

            if canonical_name not in self.registry:

                self.registry[canonical_name] = {}

            self.registry[canonical_name]["canonical_name"] = canonical_name

            self.registry[canonical_name]["leaderboard_score"] = row["leaderboard_score"]

            self.registry[canonical_name]["mmlu"] = row["mmlu"]

            self.registry[canonical_name]["gpqa"] = row["gpqa"]

            self.registry[canonical_name]["math"] = row["math"]

            self.registry[canonical_name]["ifeval"] = row["ifeval"]

            self.registry[canonical_name]["parameters_billion"] = row["parameters_billion"]

            self.registry[canonical_name]["model_type"] = row["model_type"]

    def get_model(self, model_name):

        canonical_name = self.normalizer.normalize(model_name)

        return self.registry.get(canonical_name, None)

    def get_all_models(self):

        return self.registry
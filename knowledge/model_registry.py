import os
import pandas as pd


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

    def normalize_name(self, name):

        if pd.isna(name):
            return ""

        name = str(name).lower()

        name = name.replace("openai:", "")
        name = name.replace("anthropic:", "")
        name = name.replace("google:", "")
        name = name.replace("meta:", "")

        name = name.replace("/", " ")

        name = name.strip()

        return name

    def build_registry(self):

        registry = {}

        # -------- Cost Dataset --------

        for _, row in self.cost_df.iterrows():

            model = self.normalize_name(row["name"])

            if model not in registry:

                registry[model] = {}

            registry[model]["provider"] = row["vendor"]

            registry[model]["cost"] = row["prompt_price_per_1m_tokens"]

            registry[model]["context_length"] = row["context_length"]

        # -------- Performance Dataset --------

        for _, row in self.performance_df.iterrows():

            model = self.normalize_name(row["model_name"])

            if model not in registry:

                registry[model] = {}

            registry[model]["leaderboard_score"] = row["leaderboard_score"]

            registry[model]["mmlu"] = row["mmlu"]

            registry[model]["gpqa"] = row["gpqa"]

            registry[model]["math"] = row["math"]

            registry[model]["ifeval"] = row["ifeval"]

        return registry
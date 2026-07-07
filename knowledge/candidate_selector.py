import os
import pandas as pd


class CandidateSelector:

    def __init__(self):

        base_path = os.path.dirname(__file__)

        self.performance_df = pd.read_csv(
            os.path.join(
                base_path,
                "..",
                "datasets",
                "performance_dataset.csv"
            )
        )

        self.cost_df = pd.read_csv(
            os.path.join(
                base_path,
                "..",
                "datasets",
                "cost_dataset.csv"
            )
        )

    def select_models(

        self,

        min_performance=75,

        max_prompt_price=5

    ):

        # Select high-performance models
        performance_models = self.performance_df[
            self.performance_df["leaderboard_score"] >= min_performance
        ]

        # Select low-cost models
        cost_models = self.cost_df[
            self.cost_df["prompt_price_per_1m_tokens"] <= max_prompt_price
        ]

        # Get model names
        performance_names = set(performance_models["model_name"])

        cost_names = set(cost_models["name"])

        # Common models
        selected = performance_names.intersection(cost_names)

        return list(selected)
import os
import pandas as pd


class DeploymentGenerator:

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

        self.hardware_df = pd.read_csv(
            os.path.join(
                base_path,
                "..",
                "datasets",
                "hardware_dataset.csv"
            )
        )

    def generate_deployments(self):

        deployments = []

        # Remove duplicate models
        models = self.cost_df["name"].drop_duplicates()

        # Remove duplicate hardware
        hardware = self.hardware_df["hardware_name"].drop_duplicates()

        for model in models:

            for hw in hardware:

                deployments.append(

                    {

                        "model_name": model,

                        "hardware_name": hw

                    }

                )

        return deployments
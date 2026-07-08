import os
import ast
import pandas as pd

from knowledge.alias_normalizer import AliasNormalizer


class CostRegistry:

    def __init__(self):

        self.normalizer = AliasNormalizer()

        self.registry = {}

        base_path = os.path.dirname(__file__)

        self.df = pd.read_csv(

            os.path.join(

                base_path,

                "..",

                "datasets",

                "cost_dataset.csv"

            )

        )

        self.build_registry()

    def build_registry(self):

        for _, row in self.df.iterrows():

            model = self.normalizer.normalize(

                row["name"]

            )

            self.registry[model] = {

                "provider": row["vendor"],

                "prompt_price": row["prompt_price_per_1m_tokens"],

                "completion_price": row["completion_price_per_1m_tokens"],

                "context_length": row["context_length"],

                "architecture": row["architecture_modality"],

                "input_modalities": ast.literal_eval(row["input_modalities"]),

                "output_modalities": ast.literal_eval(row["output_modalities"])

            }

    def get_model(self, model_name):

        model = self.normalizer.normalize(model_name)

        return self.registry.get(model)

    def get_all_models(self):

        return self.registry

    def get_low_cost_models(

        self,

        max_prompt_price=1.0

    ):

        selected = {}

        for model, info in self.registry.items():

            if info["prompt_price"] <= max_prompt_price:

                selected[model] = info

        return selected
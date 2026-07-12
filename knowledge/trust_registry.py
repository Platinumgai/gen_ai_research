import os
import pandas as pd


class TrustRegistry:

    def __init__(self):

        self.registry = {}

        base_path = os.path.dirname(__file__)

        self.df = pd.read_csv(

            os.path.join(

                base_path,

                "..",

                "datasets",

                "trust_dataset.csv"

            )

        )

        self.build_registry()

    def build_registry(self):

        for _, row in self.df.iterrows():

            key = (

                row["industry"].strip().lower(),

                row["use_case"].strip().lower()

            )

            self.registry[key] = {

                "industry": row["industry"],

                "use_case": row["use_case"],

                "hallucination_risk": row["hallucination_risk"],

                "verification_level": row["verification_level"],

                "compliance_level": row["compliance_level"],

                "privacy_requirement": row["privacy_requirement"]

            }

    def get_trust(self, industry, use_case):

        key = (

            industry.strip().lower(),

            use_case.strip().lower()

        )

        return self.registry.get(key)

    def get_all(self):

        return self.registry
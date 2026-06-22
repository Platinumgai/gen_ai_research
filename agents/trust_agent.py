import pandas as pd
import os


class TrustAgent:

    def __init__(self):

        self.df = pd.read_csv(
            os.path.join(os.path.dirname(__file__), "..", "datasets", "trust_dataset.csv")
        )


    def calculate_score(self,
                        industry,
                        use_case):


        row = self.df[

            (self.df["industry"]==industry)

            &

            (self.df["use_case"]==use_case)

        ]


        risk_map={

            'Low':100,

            'Medium':70,

            'High':40

        }


        hallucination = risk_map[
            row.iloc[0]["hallucination_risk"]
        ]


        verification = risk_map[
            row.iloc[0]["verification_level"]
        ]


        compliance = risk_map[
            row.iloc[0]["compliance_level"]
        ]


        privacy = risk_map[
            row.iloc[0]["privacy_requirement"]
        ]



        trust_score=(

            hallucination+

            verification+

            compliance+

            privacy

        )/4



        return trust_score
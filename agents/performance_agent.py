import pandas as pd
import os
import pandas as pd
import os


class PerformanceAgent:


    def __init__(self):


        self.df = pd.read_csv(

            os.path.join(
                os.path.dirname(__file__),
                "..",
                "datasets",
                "performance_dataset.csv"
            )

        )

    


    def calculate_score(self, model_name):

        model_name = model_name.split(":")[-1].strip().lower()


        self.df["model_name"] = (

            self.df["model_name"]

            .astype(str)

            .str.strip()

            .str.lower()

        )


        row = self.df[

            self.df["model_name"]

            == model_name

        ]


        estimated_scores = {


            'OpenAI: GPT-4o-mini':88,


            'OpenAI: GPT-4o':92,


            'OpenAI: GPT-5':96,


            'Claude-4':95,


            'Gemini-2.5-Pro':94


            }


        if row.empty:


            if model_name in estimated_scores:


                return estimated_scores[model_name]



            return 80


        leaderboard = row.iloc[0]["leaderboard_score"]
        mmlu = row.iloc[0]["mmlu"]
        gpqa = row.iloc[0]["gpqa"]
        math = row.iloc[0]["math"]
        ifeval = row.iloc[0]["ifeval"]


        score = (

            leaderboard +
            mmlu +
            gpqa +
            math +
            ifeval

        ) / 5
        
        return round(score, 2)

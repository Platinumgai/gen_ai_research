import pandas as pd
import os


class CostAgent:


    def __init__(self):


        self.cost_df = pd.read_csv(

            os.path.join(
                os.path.dirname(__file__),
                "..",
                "datasets",
                "cost_dataset.csv"
            )

        )



        self.usecase_df = pd.read_csv(

            os.path.join(
                os.path.dirname(__file__),
                "..",
                "datasets",
                "usecases.csv"
            )

        )



        self.hardware_df = pd.read_csv(

            os.path.join(
                os.path.dirname(__file__),
                "..",
                "datasets",
                "hardware_dataset.csv"
            )

        )




    def calculate_score(

            self,

            industry,

            use_case,

            model_name,

            hardware_name

    ):



        #########################################

        # usecase

        #########################################


        usecase = self.usecase_df[


            (self.usecase_df["industry"]==industry)

            &

            (self.usecase_df["use_case"]==use_case)

        ]


        if usecase.empty:
            raise ValueError(
                f"Usecase not found: {industry} - {use_case}"
            )




        requests_day = usecase.iloc[0][

            "requests_per_day"

        ]


        input_tokens = usecase.iloc[0][

            "avg_input_tokens"

        ]


        output_tokens = usecase.iloc[0][

            "avg_output_tokens"

        ]



        #########################################

        # model pricing

        #########################################



        model = self.cost_df[


            self.cost_df["name"]

            == model_name


        ]


        if model.empty:
            raise ValueError(
                f"Model not found in cost_dataset: {model_name}"
            )




        prompt_price = model.iloc[0][


            "prompt_price_per_1m_tokens"

        ]



        completion_price = model.iloc[0][


            "completion_price_per_1m_tokens"

        ]



        #########################################

        # token usage


        #########################################


        monthly_requests = requests_day*30




        total_input = (


            monthly_requests

            *

            input_tokens

        )



        total_output = (


            monthly_requests

            *

            output_tokens

        )





        input_cost=(


            total_input

            /1_000_000

        )*prompt_price




        output_cost=(


            total_output

            /1_000_000

        )*completion_price




        api_cost = input_cost+output_cost




        #########################################

        # hardware


        #########################################



        hardware = self.hardware_df[


            self.hardware_df["hardware_name"]

            == hardware_name


        ]


        if hardware.empty:
            raise ValueError(
                f"Hardware not found: {hardware_name}"
            )




        hw_cost = hardware.iloc[0][


            "approx_cost_usd"

        ]



        monthly_hw = hw_cost/60




        #########################################


        #total


        #########################################



        total_cost = api_cost+monthly_hw





        cost_score=max(


            0,


            100-total_cost/100


        )





        return {

        "api_cost": float(round(api_cost,2)),

        "hardware_cost": float(round(monthly_hw,2)),

        "total_cost": float(round(total_cost,2)),

        "cost_score": float(round(cost_score,2))

}

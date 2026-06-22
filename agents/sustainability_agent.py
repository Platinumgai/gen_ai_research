import pandas as pd
import os



class SustainabilityAgent:



    def __init__(self):



        self.df=pd.read_csv(



            os.path.join(

                os.path.dirname(__file__),

                "..",

                "datasets",

                "sustainability_dataset.csv"

            )

        )




    def calculate_score(

            self,

            hardware_name

    ):



        row=self.df[


            self.df["hardware_name"]

            ==hardware_name


        ]




        if row.empty:


            print(

                "Hardware not found"

            )

            return None





        energy=row.iloc[0][

            "energy_kwh_month"

        ]



        carbon=row.iloc[0][

            "carbon_kg_month"

        ]



        water=row.iloc[0][

            "water_liters_month"

        ]





        energy_score=max(

            0,

            100-energy/10

        )



        carbon_score=max(

            0,

            100-carbon/10

        )



        water_score=max(

            0,

            100-water/20

        )






        sustainability_score=(



            energy_score+

            carbon_score+

            water_score



        )/3






        return round(

            sustainability_score,

            2

        )

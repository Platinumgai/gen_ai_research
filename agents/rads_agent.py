
from agents.cost_agent import CostAgent
from agents.trust_agent import TrustAgent
from agents.performance_agent import PerformanceAgent
from agents.sustainability_agent import SustainabilityAgent





class RADSAgent:




    def __init__(self):



        self.cost_agent=CostAgent()


        self.trust_agent=TrustAgent()


        self.performance_agent=PerformanceAgent()


        self.sustainability_agent=SustainabilityAgent()




    def calculate_rads(

            self,

            industry,

            use_case,

            model_name,

            hardware_name

    ):




        cost=self.cost_agent.calculate_score(



                    industry,

                    use_case,

                    model_name,

                    hardware_name

        )
                
        print("\n===== DEBUG =====")
        print("Industry:", industry)
        print("Use Case:", use_case)
        print("Model:", model_name)
        print("Hardware:", hardware_name)
        print("Cost Agent Output:", cost)
        print("=================\n")

        
        cost_score=cost['cost_score']





        trust_score=self.trust_agent.calculate_score(


                            industry,

                            use_case

        )





        performance_score= self.performance_agent.calculate_score(


                    model_name

        )





        sustainability_score=self.sustainability_agent.calculate_score(

                    hardware_name

            )
        if performance_score is None:
            raise ValueError(
            "Performance Agent failed"
        )

        if trust_score is None:
            raise ValueError(
            "Trust Agent failed"
        )

        if sustainability_score is None:
            raise ValueError(
            "Sustainability Agent failed"
        )

        if cost is None:
            raise ValueError(
            "Cost Agent failed"
        )



        rads=(



                0.30*cost_score+


                0.30*trust_score+


                0.20*sustainability_score+


                0.20*performance_score




        )





        return{


            'cost_score':cost_score,


            'trust_score':trust_score,


            'performance_score':performance_score,


            'sustainability_score':sustainability_score,


            'RADS':round(

                rads,

                2

            )


        }

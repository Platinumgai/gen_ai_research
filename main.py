
from agents.trust_agent import TrustAgent
from agents.performance_agent import PerformanceAgent
from agents.sustainability_agent import SustainabilityAgent
from agents.cost_agent import CostAgent
from agents.rads_agent import RADSAgent





agent=TrustAgent()

Trustscore=agent.calculate_score(

        "Healthcare",

        "Medical Diagnosis Assistant"

)

print(Trustscore)






agent = PerformanceAgent()


performance_score = agent.calculate_score(

    "01-ai/Yi-1.5-34B"

)


print(performance_score)



agent=SustainabilityAgent()



sustainability_score=agent.calculate_score(


    "H100 NVL"

)



print(sustainability_score)



agent=CostAgent()


cost_score=agent.calculate_score(

        "Healthcare",

        "Medical Diagnosis Assistant",

        "OpenAI: GPT-4o-mini",

        "H100 NVL"

)


print(cost_score)
        





agent=RADSAgent()

rads_score=agent.calculate_rads(



        "Healthcare",

        "Medical Diagnosis Assistant",


        "OpenAI: GPT-4o-mini",


        "H100 NVL"



)



print(rads_score)


from tools.sustainability_tool import SustainabilityTool


tool = SustainabilityTool()


sustainability_tool_score = tool.run(

        "H100 NVL"

)


print(sustainability_tool_score)
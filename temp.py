from agents.trust_agent import TrustAgent

agent = TrustAgent()

score = agent.calculate_score(

    "Healthcare",

    "Medical Diagnosis Assistant"

)

print(score)
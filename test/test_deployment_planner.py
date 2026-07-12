from knowledge.candidate_selector import CandidateSelector
from planning.deployment_planner import DeploymentPlanner

selector = CandidateSelector()

planner = DeploymentPlanner()

models = selector.select_candidates(

    top_percent=10,

    max_prompt_price=1

)

plans = planner.create_plan(

    models,

    deployment_category="Cloud"

)

print()

print("="*80)

print("DEPLOYMENT PLANS")

print("="*80)

print()

for plan in plans:

    print("-"*80)

    print("Model :", plan["model_name"])

    print("Hardware :", plan["hardware_name"])

    print("Deployment :", plan["deployment_category"])

    print("Memory :", plan["memory_gb"])

    print("Performance :", plan["leaderboard_score"])

    print("Prompt Price :", plan["prompt_price"])

    print()
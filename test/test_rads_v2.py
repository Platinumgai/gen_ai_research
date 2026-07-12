from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from knowledge.candidate_selector import CandidateSelector
from intelligence.deployment_reasoner import DeploymentReasoner
from agents.rads_agent import RADSAgent

selector = CandidateSelector()

reasoner = DeploymentReasoner()

rads = RADSAgent()

# Step 1
candidates = selector.select_candidates(
    top_percent=10,
    max_prompt_price=1
)

# Step 2
plans = reasoner.reason(candidates)

print("\n" + "=" * 80)
print("RADS RESULTS")
print("=" * 80)

for plan in plans:

    # Ignore API-only or invalid deployments
    if plan["deployment_mode"] != "Local":
        continue

    # Convert reasoner's output to deployment plan
    deployment = {

        "model_name": plan["model"],

        "hardware_name": plan["recommended_hardware"],

        "prompt_price": next(
            m["prompt_price"]
            for m in candidates
            if m["original_name"] == plan["model"]
        ),

        "leaderboard_score": next(
            m["leaderboard_score"]
            for m in candidates
            if m["original_name"] == plan["model"]
        )

    }

    result = rads.calculate_rads(

        industry="Healthcare",

        use_case="Medical Diagnosis",

        deployment_plan=deployment

    )

    print(result)
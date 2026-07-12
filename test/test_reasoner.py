from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from knowledge.candidate_selector import CandidateSelector

from intelligence.deployment_reasoner import DeploymentReasoner


selector = CandidateSelector()

reasoner = DeploymentReasoner()

candidates = selector.select_candidates(

    top_percent=10,

    max_prompt_price=1

)

plans = reasoner.reason(candidates)

print()

print("="*80)

print("DEPLOYMENT REASONER")

print("="*80)

print()

for plan in plans:

    print("-"*70)

    for k, v in plan.items():

        print(f"{k}: {v}")

    print()
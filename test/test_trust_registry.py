from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from knowledge.trust_registry import TrustRegistry

registry = TrustRegistry()

print()

print("Total Trust Policies")

print(len(registry.get_all()))

print()

print("=" * 70)

policy = registry.get_trust(

    "Healthcare",

    "Medical Diagnosis Assistant"

)

print(policy)
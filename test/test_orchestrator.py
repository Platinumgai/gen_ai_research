from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from orchestration.orchestrator_agent import OrchestratorAgent

agent = OrchestratorAgent()

result = agent.execute(

    industry="Healthcare",

    use_case="Medical Diagnosis",

    objective="balanced"

)

print()

print(result)
from optimizer.deployment_optimizer import DeploymentOptimizer
from optimizer.deployment_ranker import DeploymentRanker
from reasoning.decision_engine import DecisionEngine


optimizer = DeploymentOptimizer()

results = optimizer.evaluate(

    "Healthcare",

    "Medical Diagnosis Assistant"

)

ranker = DeploymentRanker()

top = ranker.rank(

    results,

    top_k=1

)

engine = DecisionEngine()

report = engine.explain(

    top[0]

)

print()

print("="*80)

print("FINAL ENTERPRISE RECOMMENDATION")

print("="*80)

print()

print(report)
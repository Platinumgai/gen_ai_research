from optimizer.deployment_optimizer import DeploymentOptimizer

from optimizer.deployment_ranker import DeploymentRanker


optimizer = DeploymentOptimizer()

results = optimizer.evaluate(

    "Healthcare",

    "Medical Diagnosis Assistant"

)

ranker = DeploymentRanker()

top = ranker.rank(

    results,

    top_k=10

)

print()

print("="*80)

print("TOP DEPLOYMENTS")

print("="*80)

for i, deployment in enumerate(top, start=1):

    print()

    print(f"Rank {i}")

    print(f"Model : {deployment['model_name']}")

    print(f"Hardware : {deployment['hardware_name']}")

    print(f"RADS : {deployment['RADS']:.2f}")
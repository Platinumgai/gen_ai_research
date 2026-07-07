from optimizer.deployment_optimizer import DeploymentOptimizer


optimizer = DeploymentOptimizer()

results = optimizer.evaluate(

    industry="Healthcare",

    use_case="Medical Diagnosis Assistant"

)

print()

print("Total Successful Deployments")

print(len(results))

print()

for item in results[:5]:

    print(item)
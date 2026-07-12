from optimizer.deployment_generator import DeploymentGenerator


generator = DeploymentGenerator()

deployments = generator.generate_deployments()

print(f"Total Deployments: {len(deployments)}")

print()

for deployment in deployments[:10]:

    print(deployment)
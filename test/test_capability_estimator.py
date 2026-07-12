from knowledge.performance_registry import PerformanceRegistry

from intelligence.capability_estimator import CapabilityEstimator

registry = PerformanceRegistry()

estimator = CapabilityEstimator()

models = registry.get_top_models(1)

print()

print("="*80)

print("MODEL CAPABILITY ESTIMATION")

print("="*80)

print()

for model in models[:10]:

    capability = estimator.estimate(model)

    print("-"*70)

    print(model["original_name"])

    print("Parameters :", model["parameters_billion"])

    print("Deployment :", capability["deployment_mode"])

    print("Estimated VRAM :", capability["estimated_vram"],"GB")

    print()
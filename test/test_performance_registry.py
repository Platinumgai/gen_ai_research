from knowledge.performance_registry import PerformanceRegistry

registry = PerformanceRegistry()

print()

print("Total Models")

print(len(registry.get_all_models()))

print()

print("="*70)

print("HIGH PERFORMANCE MODELS")

print("="*70)

top_models = registry.get_top_models(10)

print(len(top_models))

for model in top_models[:10]:

    print()

    print(model["original_name"])

    print(model["leaderboard_score"])
from knowledge.cost_registry import CostRegistry

registry = CostRegistry()

print()

print("Total Models")

print(len(registry.get_all_models()))

print()

print("="*70)

print("CHEAP MODELS")

print("="*70)

cheap = registry.get_low_cost_models(0.5)

count = 0

for model, info in cheap.items():

    print()

    print(model)

    print(info)

    count += 1

    if count == 10:

        break
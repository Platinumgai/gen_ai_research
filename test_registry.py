from knowledge.model_registry import ModelRegistry

registry = ModelRegistry()

models = registry.build_registry()

print()

print("Total Models")

print(len(models))

print()

count = 0

for model, info in models.items():

    print(model)

    print(info)

    print()

    count += 1

    if count == 10:
        break
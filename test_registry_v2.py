from knowledge.model_registry import ModelRegistry

registry = ModelRegistry()

models = registry.get_all_models()

print()

print("Total Models")

print(len(models))

print()

count = 0

for model, info in models.items():

    print("=" * 80)

    print(model)

    print()

    for key, value in info.items():

        print(f"{key:25} : {value}")

    print()

    count += 1

    if count == 5:
        break
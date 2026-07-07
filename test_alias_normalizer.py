from knowledge.alias_normalizer import AliasNormalizer

normalizer = AliasNormalizer()

models = [

    "OpenAI: GPT-4o-mini",

    "openai/gpt-4o-mini",

    "meta-llama/Llama-3.1-8B-Instruct",

    "Qwen/Qwen2.5-72B",

    "DeepSeek-AI/DeepSeek-R1"

]

for model in models:

    print()

    print("Original :", model)

    print("Normalized :", normalizer.normalize(model))
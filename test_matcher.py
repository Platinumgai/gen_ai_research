from knowledge.model_matcher import ModelMatcher

matcher = ModelMatcher()

models = [

    "gpt-4o",

    "gpt-4o-mini",

    "claude-3.7-sonnet",

    "llama-3.1-8b"

]

target = "OpenAI: GPT-4o-mini"

model, score = matcher.find_best_match(

    target,

    models

)

print()

print("Target Model")

print(target)

print()

print("Matched Model")

print(model)

print()

print("Similarity")

print(round(score,3))
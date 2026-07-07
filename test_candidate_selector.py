from knowledge.candidate_selector import CandidateSelector


selector = CandidateSelector()

models = selector.select_models(

    min_performance=75,

    max_prompt_price=5

)

print()

print("Selected Models")

print("-"*50)

for model in models:

    print(model)
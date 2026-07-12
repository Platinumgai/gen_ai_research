from knowledge.candidate_selector import CandidateSelector

selector = CandidateSelector()

models = selector.select_candidates(

    top_percent=10,

    max_prompt_price=1

)

print()

print("="*80)

print("SELECTED CANDIDATES")

print("="*80)

print()

print("Total Selected Models")

print(len(models))

print()

for model in models[:10]:

    print("-"*80)

    print("Model :", model["original_name"])

    print("Canonical :", model["canonical_name"])

    print("Provider :", model["provider"])

    print("Leaderboard :", model["leaderboard_score"])

    print("Prompt Price :", model["prompt_price"])

    print("Context :", model["context_length"])

    print()
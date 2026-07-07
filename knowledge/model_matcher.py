from difflib import SequenceMatcher


class ModelMatcher:

    def normalize(self, name):

        if not name:
            return ""

        name = str(name).lower()

        # Remove provider prefixes
        prefixes = [
            "openai:",
            "anthropic:",
            "google:",
            "meta:",
            "mistral:",
            "nvidia:",
            "amazon:",
            "perplexity:",
            "moonshotai:",
        ]

        for prefix in prefixes:
            name = name.replace(prefix, "")

        # Remove repository names
        name = name.replace("meta-llama/", "")
        name = name.replace("qwen/", "")
        name = name.replace("mistralai/", "")

        # Remove extra spaces
        name = name.replace("/", " ")
        name = " ".join(name.split())

        return name.strip()

    def similarity(self, model1, model2):

        model1 = self.normalize(model1)
        model2 = self.normalize(model2)

        return SequenceMatcher(
            None,
            model1,
            model2
        ).ratio()

    def find_best_match(self, target_model, candidate_models, threshold=0.85):

        best_model = None
        best_score = 0

        for model in candidate_models:

            score = self.similarity(target_model, model)

            if score > best_score:
                best_score = score
                best_model = model

        if best_score >= threshold:
            return best_model, best_score

        return None, best_score
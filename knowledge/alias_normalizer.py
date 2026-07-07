import re


class AliasNormalizer:

    def __init__(self):

        self.provider_prefixes = [

            "openai:",
            "anthropic:",
            "google:",
            "meta:",
            "mistral:",
            "amazon:",
            "perplexity:",
            "moonshotai:",
            "nvidia:",
            "deepseek:",
            "cohere:"
        ]

        self.repository_prefixes = [

            "meta-llama/",
            "qwen/",
            "mistralai/",
            "deepseek-ai/",
            "google/",
            "microsoft/"
        ]

    def normalize(self, model_name):

        if model_name is None:
            return ""

        model_name = str(model_name).lower().strip()

        # Remove provider prefixes
        for prefix in self.provider_prefixes:
            if model_name.startswith(prefix):
                model_name = model_name[len(prefix):].strip()

        # Remove repository prefixes
        for prefix in self.repository_prefixes:
            if model_name.startswith(prefix):
                model_name = model_name[len(prefix):].strip()

        # Replace separators with spaces
        model_name = model_name.replace("/", " ")
        model_name = model_name.replace("_", " ")
        model_name = model_name.replace("-", " ")

        # Remove duplicate spaces
        model_name = re.sub(r"\s+", " ", model_name)

        return model_name.strip()
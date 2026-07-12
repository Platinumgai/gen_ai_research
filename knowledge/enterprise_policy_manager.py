class EnterprisePolicyManager:
    
    def __init__(self):

        self.policies = {

            "Healthcare": {

                "top_percent": 5,

                "max_prompt_price": 2,

                "min_context_length": 32000,

                "preferred_model_type": "Open Source"

            },

            "Finance": {

                "top_percent": 10,

                "max_prompt_price": 3,

                "min_context_length": 64000,

                "preferred_model_type": "Closed Source"

            },

            "Education": {

                "top_percent": 20,

                "max_prompt_price": 0.5,

                "min_context_length": 16000,

                "preferred_model_type": "Any"

            },

            "Software Development": {

                "top_percent": 10,

                "max_prompt_price": 1,

                "min_context_length": 128000,

                "preferred_model_type": "Open Source"

            }

        }

    def get_policy(self, industry):

        return self.policies.get(

            industry,

            {

                "top_percent": 10,

                "max_prompt_price": 1,

                "min_context_length": 32000,

                "preferred_model_type": "Any"

            }

        )
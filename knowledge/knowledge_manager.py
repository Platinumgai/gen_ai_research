class KnowledgeManager:

    def __init__(self):

        self.model_rules = {

            "Healthcare":[

                "OpenAI: GPT-4o",

                "OpenAI: GPT-4o-mini",

                "Claude 3.7 Sonnet",

                "Llama 3.1 70B",

                "Qwen2.5 72B"

            ],

            "Finance":[

                "OpenAI: GPT-4o",

                "Claude 3.7 Sonnet",

                "DeepSeek V3",

                "Qwen2.5 72B"

            ],

            "Education":[

                "GPT-4o-mini",

                "Llama3.1",

                "Gemma3",

                "Qwen2.5"

            ]

        }

        self.hardware_rules = {

            "Healthcare":[

                "H100 NVL",

                "RTX4090",

                "Cloud API"

            ],

            "Finance":[

                "H100 NVL",

                "A100 80GB PCIe",

                "Cloud API"

            ],

            "Education":[

                "RTX4090",

                "RTX4080",

                "Cloud API"

            ]

        }

    def recommend(

        self,

        industry

    ):

        return {

            "models": self.model_rules.get(

                industry,

                []

            ),

            "hardware": self.hardware_rules.get(

                industry,

                []

            )

        }
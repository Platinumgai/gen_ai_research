class CapabilityEstimator:
    
    def estimate(self, model):

        parameters = model.get("parameters_billion")

        original_name = model.get(
            "original_name",
            ""
        ).lower()

        # Closed-source API models
        api_keywords = [

            "gpt",

            "claude",

            "gemini"

        ]

        if any(

            keyword in original_name

            for keyword in api_keywords

        ):

            return {

                "deployment_mode": "API",

                "estimated_vram": 0

            }

        if parameters is None:

            return {

                "deployment_mode": "Unknown",

                "estimated_vram": 24

            }

        if parameters <= 7:

            vram = 16

        elif parameters <= 13:

            vram = 24

        elif parameters <= 32:

            vram = 48

        elif parameters <= 70:

            vram = 80

        else:

            vram = 120

        return {

            "deployment_mode": "Local",

            "estimated_vram": vram

        }
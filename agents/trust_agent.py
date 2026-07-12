from knowledge.trust_registry import TrustRegistry


class TrustAgent:

    def __init__(self):

        self.registry = TrustRegistry()

        self.risk_map = {

            "Low": 100,

            "Medium": 70,

            "High": 40

        }

    def calculate_score(
        self,
        industry,
        use_case
    ):

        trust_data = self.registry.get_trust(
            industry,
            use_case
        )

        if trust_data is None:

            raise ValueError(
                f"No Trust Policy found for "
                f"Industry='{industry}' "
                f"Use Case='{use_case}'"
            )

        hallucination = self.risk_map[
            trust_data["hallucination_risk"]
        ]

        verification = self.risk_map[
            trust_data["verification_level"]
        ]

        compliance = self.risk_map[
            trust_data["compliance_level"]
        ]

        privacy = self.risk_map[
            trust_data["privacy_requirement"]
        ]

        trust_score = (

            hallucination +

            verification +

            compliance +

            privacy

        ) / 4

        return trust_score
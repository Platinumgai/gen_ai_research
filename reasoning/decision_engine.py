from config.llm_config import llm


class DecisionEngine:

    def explain(self, deployment):

        prompt = f"""
You are a Senior Enterprise AI Deployment Consultant.

Analyze the following deployment and explain why it is recommended.

Deployment Details

Model:
{deployment['model_name']}

Hardware:
{deployment['hardware_name']}

Evaluation Scores

Cost Score:
{deployment['cost_score']}

Trust Score:
{deployment['trust_score']}

Performance Score:
{deployment['performance_score']}

Sustainability Score:
{deployment['sustainability_score']}

Overall RADS Score:
{deployment['RADS']}

Instructions

Explain:

1. Why this deployment is recommended.

2. Main strengths.

3. Main weaknesses.

4. Possible deployment risks.

5. Suggestions for improvement.

6. Final conclusion.

Do not invent numerical values.

Base your reasoning only on the given scores.
"""

        response = llm.invoke(prompt)

        return response
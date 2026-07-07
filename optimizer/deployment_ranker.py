class DeploymentRanker:

    def rank(

        self,

        deployments,

        top_k=10

    ):

        ranked = sorted(

            deployments,

            key=lambda x: x["RADS"],

            reverse=True

        )

        return ranked[:top_k]
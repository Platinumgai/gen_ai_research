from intelligence.capability_estimator import CapabilityEstimator
from knowledge.hardware_registry import HardwareRegistry


class DeploymentReasoner:

    def __init__(self):

        self.estimator = CapabilityEstimator()

        self.hardware_registry = HardwareRegistry()

    def reason(self, candidate_models):

        recommendations = []

        hardware = self.hardware_registry.get_all_hardware()

        for model in candidate_models:

            capability = self.estimator.estimate(model)

            deployment_mode = capability["deployment_mode"]

            estimated_vram = capability["estimated_vram"]

            # API Models
            if deployment_mode == "API":

                recommendations.append({

                    "model": model["original_name"],

                    "deployment_mode": "API",

                    "recommended_hardware": "No GPU Required",

                    "reason":

                    "Closed-source API model"

                })

                continue

            compatible = []

            for gpu in hardware.values():

                if gpu["memory_gb"] >= estimated_vram:

                    compatible.append(gpu)

            if len(compatible) == 0:

                recommendations.append({

                    "model": model["original_name"],

                    "deployment_mode": "Not Deployable",

                    "recommended_hardware": None,

                    "reason":

                    "No compatible hardware"

                })

                continue

            best_gpu = min(

                compatible,

                key=lambda x: x["approx_cost_usd"]

            )

            recommendations.append({

                "model": model["original_name"],

                "deployment_mode": "Local",

                "recommended_hardware":

                best_gpu["hardware_name"],

                "estimated_vram":

                estimated_vram,

                "hardware_memory":

                best_gpu["memory_gb"],

                "hardware_cost":

                best_gpu["approx_cost_usd"],

                "reason":

                "Lowest-cost compatible hardware"

            })

        return recommendations
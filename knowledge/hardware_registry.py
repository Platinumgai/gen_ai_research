import os
import pandas as pd


class HardwareRegistry:

    def __init__(self):

        self.registry = {}

        base_path = os.path.dirname(__file__)

        self.df = pd.read_csv(
            os.path.join(
                base_path,
                "..",
                "datasets",
                "hardware_dataset.csv"
            )
        )

        self.build_registry()

    def build_registry(self):

        for _, row in self.df.iterrows():

            self.registry[row["hardware_name"]] = {

                "hardware_name": row["hardware_name"],

                "hardware_type": row["hardware_type"],

                "manufacturer": row["manufacturer"],

                "memory_gb": row["memory_gb"],

                "memory_bandwidth_gbps": row["memory_bandwidth_gbps"],

                "power_watts": row["power_watts"],

                "approx_cost_usd": row["approx_cost_usd"],

                "supports_partitioning": row["supports_partitioning"],

                "deployment_category": row["deployment_category"]

            }

    def get_hardware(self, hardware_name):

        return self.registry.get(hardware_name)

    def get_all_hardware(self):

        return self.registry

    def get_high_memory_hardware(self, min_memory=40):

        result = {}

        for name, info in self.registry.items():

            if info["memory_gb"] >= min_memory:

                result[name] = info

        return result

    def get_low_power_hardware(self, max_power=350):

        result = {}

        for name, info in self.registry.items():

            if info["power_watts"] <= max_power:

                result[name] = info

        return result

    def get_by_deployment(self, deployment_category):

        result = {}

        for name, info in self.registry.items():

            if info["deployment_category"] == deployment_category:

                result[name] = info

        return result
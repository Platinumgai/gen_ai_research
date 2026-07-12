import os
import pandas as pd

from config.settings import PROCESSED_DATA_FOLDER


class MasterCatalogBuilder:

    def __init__(self):

        self.processed_folder = PROCESSED_DATA_FOLDER

    def build(self):

        model_path = os.path.join(
            self.processed_folder,
            "model_catalog.csv"
        )

        benchmark_path = os.path.join(
            self.processed_folder,
            "benchmark_catalog.csv"
        )

        model_df = pd.read_csv(model_path)

        if os.path.exists(benchmark_path):

            benchmark_df = pd.read_csv(benchmark_path)

            master_df = pd.merge(

                model_df,

                benchmark_df,

                how="left",

                on="model_id"

            )

        else:

            print("Benchmark catalog not found.")

            print("Creating Master Catalog using only Model Catalog.")

            master_df = model_df.copy()

        master_path = os.path.join(

            self.processed_folder,

            "master_catalog.csv"

        )

        master_df.to_csv(

            master_path,

            index=False

        )

        print()

        print("Master Catalog Created")

        print(master_path)

        print()

        print("Total Models")

        print(len(master_df))

        return master_df
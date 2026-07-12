import json
import pandas as pd
import os

from config.settings import (
    RAW_DATA_FOLDER,
    PROCESSED_DATA_FOLDER
)


class CatalogBuilder:

    def __init__(self):

        os.makedirs(PROCESSED_DATA_FOLDER, exist_ok=True)

    def build(self):

        json_path = os.path.join(

            RAW_DATA_FOLDER,

            "openrouter_models.json"

        )

        with open(json_path, "r", encoding="utf-8") as file:

            data = json.load(file)

        models = []

        for model in data["data"]:

            pricing = model.get("pricing", {})

            architecture = model.get("architecture", {})

            models.append({

                "model_id": model.get("id"),

                "canonical_name": model.get("name"),

                "provider": model.get("top_provider", {}).get("name"),

                "prompt_price": pricing.get("prompt"),

                "completion_price": pricing.get("completion"),

                "context_length": model.get("context_length"),

                "architecture": architecture.get("modality"),

                "input_modalities": architecture.get("input_modalities"),

                "output_modalities": architecture.get("output_modalities")

            })

        df = pd.DataFrame(models)

        csv_path = os.path.join(

            PROCESSED_DATA_FOLDER,

            "model_catalog.csv"

        )

        df.to_csv(

            csv_path,

            index=False

        )

        print()

        print("Catalog Created Successfully")

        print(csv_path)

        print()

        print("Total Models")

        print(len(df))

        return df
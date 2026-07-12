import requests

from updater.base_updater import BaseUpdater

from config.settings import (
    OPENROUTER_API,
    RAW_DATA_FOLDER,
    REQUEST_TIMEOUT
)


class OpenRouterUpdater(BaseUpdater):

    def __init__(self):

        super().__init__(RAW_DATA_FOLDER)

    def update(self):

        print("Downloading latest models...")

        response = requests.get(

            OPENROUTER_API,

            timeout=REQUEST_TIMEOUT

        )

        response.raise_for_status()

        data = response.json()

        path = self.save_json(

            data,

            "openrouter_models.json"

        )

        print("Saved to:", path)

        return data
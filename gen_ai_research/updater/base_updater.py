import os
import json


class BaseUpdater:

    def __init__(self, output_folder):

        self.output_folder = output_folder

        os.makedirs(self.output_folder, exist_ok=True)

    def save_json(self, data, filename):

        filepath = os.path.join(

            self.output_folder,

            filename

        )

        with open(filepath, "w", encoding="utf-8") as file:

            json.dump(

                data,

                file,

                indent=4,

                ensure_ascii=False

            )

        return filepath
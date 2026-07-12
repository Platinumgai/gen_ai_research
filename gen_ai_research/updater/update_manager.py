from updater.openrouter_updater import OpenRouterUpdater
from updater.catalog_builder import CatalogBuilder
from updater.master_catalog_builder import MasterCatalogBuilder


class UpdateManager:

    def __init__(self):

        self.openrouter = OpenRouterUpdater()

        self.catalog = CatalogBuilder()

        self.master = MasterCatalogBuilder()

    def update_everything(self):

        print("\n========== STEP 1 ==========")
        print("Updating OpenRouter Models")
        self.openrouter.update()

        print("\n========== STEP 2 ==========")
        print("Building Model Catalog")
        self.catalog.build()

        print("\n========== STEP 3 ==========")
        print("Building Master Catalog")
        self.master.build()

        print("\n==============================")
        print("All Updates Completed Successfully")
        print("==============================")
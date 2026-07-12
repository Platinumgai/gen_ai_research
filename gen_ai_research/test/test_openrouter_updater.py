from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from updater.openrouter_updater import OpenRouterUpdater

updater = OpenRouterUpdater()

models = updater.update()

print()

print("Keys")

print(models.keys())

print()

print("Total Models")

print(len(models["data"]))
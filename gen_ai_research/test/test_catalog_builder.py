from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
    
from updater.catalog_builder import CatalogBuilder

builder = CatalogBuilder()

df = builder.build()

print()

print(df.head())
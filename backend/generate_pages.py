import json
import os
from seo_generator import TEMPLATE, FRONTEND_DIR

CONFIG_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "tools",
    "configs"
)

os.makedirs(FRONTEND_DIR, exist_ok=True)

for file in os.listdir(CONFIG_DIR):
    if not file.endswith(".json"):
        continue

    with open(os.path.join(CONFIG_DIR, file)) as f:
        cfg = json.load(f)

    html = TEMPLATE \
    .replace("__TITLE__", cfg["title"]) \
    .replace("__DESCRIPTION__", cfg["description"]) \
    .replace("__TOOL__", cfg["tool"])


    out_path = os.path.join(FRONTEND_DIR, f'{cfg["tool"]}.html')

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)

    print("Generated:", out_path)

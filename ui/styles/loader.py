import json
from pathlib import Path


def load_stylesheet(template_path: str, palette_path: str) -> str:
    qss = Path(template_path).read_text(encoding="utf-8")
    palette = json.loads(Path(palette_path).read_text(encoding="utf-8"))

    for key, value in palette.items():
        qss = qss.replace(f"{{{key}}}", value)

    return qss


from pathlib import Path
import json


class Config:

    def __init__(self):
        self.BASE = Path(__file__).resolve().parent.parent.parent
        self.CONFIG_DIR = self.BASE / "Config" / "config.json"

        self.CONFIG_DIR.parent.mkdir(parents=True, exist_ok=True)

        if not self.CONFIG_DIR.exists():
            self.Write({})

    def Write(self, new_data):
        with open(self.CONFIG_DIR, "w", encoding="utf-8") as archive:
            json.dump(new_data, archive, indent=4, ensure_ascii=False)

    def Read(self):
        try:
            with open(self.CONFIG_DIR, "r", encoding="utf-8") as archive:
                return json.load(archive)

        except (json.JSONDecodeError, OSError):
            return {}

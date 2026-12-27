from pathlib import Path
import json

class Config:

    def __init__(self):
        self.BASE = Path(__file__).resolve().parent.parent.parent
        self.CONFIG_DIR = self.BASE / "Config" / "config.json"

        
    def Write(self, new_data):
        with open(self.CONFIG_DIR, "w") as archive:
            json.dump(archive, new_data, indent=4)

    def Read(self):
        with open(self.CONFIG_DIR, "r") as archive:
            data = json.load(archive)
            return data
        


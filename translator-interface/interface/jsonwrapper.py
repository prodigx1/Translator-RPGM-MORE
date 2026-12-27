import json
from pathlib import Path

"""
Wrapper to get auto informations of Translators DATA.
in "tr/base.json"
"""

class jsonhelper:
    def __init__(self):
        self.base = Path(__file__).resolve().parent.parent

        
        self.interface_file = self.base / "tr" / "base.json"
        
        with open(self.interface_file, "r") as f:
            self.data = json.load(f)

    def write(self, data):
        with open(self.interface_file, "w", encoding="utf-8") as f:
            json.dump(f, data, indent=4)

    


    
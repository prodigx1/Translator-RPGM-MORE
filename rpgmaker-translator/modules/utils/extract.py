from pathlib import Path
import json





class Extract:

    def verify_exist(self, path, error_mensage):
        if path.exists():
            return True
        
        else:
            print(error_mensage)

    
    def open_translator_archive(self, translations_folder, content_dict):
        for files in translations_folder.glob("*.json"):
            content_dict[files.name] = files.name
            with open(files, "r", encoding="utf-8") as f:
                data = json.load(f)

            for event in data["events"]:
                if event is None:
                    continue

                if "pages" not in event:
                    continue

                for page in event["pages"]:
                    for command in page["list"]:
                        if command["code"] in self.config["code-reader"]:
                            self.text = command["parameters"] 
                            content_dict[f"{files.name}"]["texts"].append({"original": self.text, "translated": "", "path": f"{files.name}.{event}.{page}.{command}"})

    def make_archives_with_translations(self, path, content_dict):
        for archive, texts in content_dict.items():
            with open(archive, "w", encoding="utf-8") as f:
                json.dump(texts, f, indent=4, ensure_ascii=False)

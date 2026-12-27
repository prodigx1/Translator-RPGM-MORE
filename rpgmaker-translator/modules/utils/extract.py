
from pathlib import Path
import json


class Extract:

    def __init__(self, config):
        self.config = config

    def verify_exist(self, path, error_message):
        if not path.exists():
            print(error_message)
            return False

        return True

    def open_translator_archive(self, translations_folder, content_dict):
        translations_folder = Path(translations_folder)

        if not self.verify_exist(
            translations_folder,
            "Pasta de traduções não encontrada."
        ):
            return content_dict

        for file in translations_folder.glob("*.json"):

            try:
                with open(file, "r", encoding="utf-8") as f:
                    data = json.load(f)

            except (json.JSONDecodeError, OSError) as error:
                print(f"Erro ao ler {file.name}: {error}")
                continue

            content_dict[file.name] = {
                "texts": []
            }

            for event_index, event in enumerate(data.get("events", [])):

                if not isinstance(event, dict):
                    continue

                for page_index, page in enumerate(event.get("pages", [])):

                    if not isinstance(page, dict):
                        continue

                    for command_index, command in enumerate(page.get("list", [])):

                        if not isinstance(command, dict):
                            continue

                        if command.get("code") not in self.config.get("code-reader", []):
                            continue

                        parameters = command.get("parameters")

                        content_dict[file.name]["texts"].append({
                            "original": parameters,
                            "translated": "",
                            "path": (
                                f"events[{event_index}]"
                                f".pages[{page_index}]"
                                f".list[{command_index}]"
                                f".parameters"
                            )
                        })

        return content_dict

    def make_archives_with_translations(self, path, content_dict):
        path = Path(path)
        path.mkdir(parents=True, exist_ok=True)

        for archive, texts in content_dict.items():

            output_path = path / archive

            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(
                    texts,
                    f,
                    indent=4,
                    ensure_ascii=False
                )

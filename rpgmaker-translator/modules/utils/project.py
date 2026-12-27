
from pathlib import Path
import json
import shutil


class Project:

    def __init__(self):
        self.BASEDIR = Path(__file__).resolve().parent.parent
        self.SEARCHWORKS = self.BASEDIR / "PlaceHere"

        self.PROJECTS = self.BASEDIR / "projects"
        self.PROJECTS_TEMP = self.PROJECTS / "temp"

        self.PROJECTS.mkdir(parents=True, exist_ok=True)
        self.PROJECTS_TEMP.mkdir(parents=True, exist_ok=True)

    def exist(self, item, notwork=None):
        if item.exists():
            return True

        if notwork is not None:
            notwork()

        return False

    def make_project_folder(self, foldername):
        project_folder = self.PROJECTS / foldername
        project_folder.mkdir(parents=True, exist_ok=True)

        return project_folder

    def make_translations_folder(self, project_folder):
        translation_folder = Path(project_folder) / "translations"
        translation_folder.mkdir(parents=True, exist_ok=True)

        return translation_folder

    def collect_game(self):
        print("Game collector not implemented yet.")

    def move_fortempfiles(self, game_folder):
        game_folder = Path(game_folder)
        data_folder = game_folder / "data"

        if not self.exist(data_folder, lambda: print(
            f"Pasta data não encontrada: {data_folder}"
        )):
            return False

        files_found = 0

        for file in data_folder.rglob("*"):
            if not file.is_file():
                continue

            if file.suffix.lower() != ".json":
                continue

            destination = self.PROJECTS_TEMP / file.name

            if destination.exists():
                print(f"Arquivo já existe no destino: {file.name}")
                continue

            shutil.move(str(file), str(destination))
            files_found += 1

        return files_found

    def out_tempfiles(self, destiny):
        destiny = Path(destiny)
        destiny.mkdir(parents=True, exist_ok=True)

        files_moved = 0

        for file in self.PROJECTS_TEMP.glob("*.json"):
            destination = destiny / file.name

            if destination.exists():
                print(f"Arquivo já existe no destino: {file.name}")
                continue

            shutil.move(str(file), str(destination))
            files_moved += 1

        return files_moved

    def make_project_file(self, path, name, data):
        path = Path(path)
        path.mkdir(parents=True, exist_ok=True)

        config_file = path / name

        with open(config_file, "w", encoding="utf-8") as archive:
            json.dump(
                data,
                archive,
                indent=4,
                ensure_ascii=False
            )

        return config_file

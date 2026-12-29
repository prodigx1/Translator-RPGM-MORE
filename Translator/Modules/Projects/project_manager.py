
from utils.project import Project
from pathlib import Path


class ProjectManager:

    def __init__(self):
        self.BASEDIR = Path(__file__).resolve().parent.parent

        self.SEARCHWORKS = self.BASEDIR / "PlaceHere"

        self.PROJECTS = self.BASEDIR / "projects"
        self.PROJECTS_TEMP = self.PROJECTS / "temp"

        self.project = Project()

    def make_project(self, game_folder_name):

        # Localizar pasta do jogo
        game_folder = self.SEARCHWORKS / game_folder_name

        if not self.project.exist(
            game_folder,
            lambda: print(f"Jogo não encontrado: {game_folder}")
        ):
            return False

        # Criar pasta do projeto
        project_folder = self.project.make_project_folder(
            foldername=game_folder_name
        )

        # Criar pasta de traduções
        translations_folder = self.project.make_translations_folder(
            project_folder
        )

        return {
            "project": project_folder,
            "translations": translations_folder,
            "game": game_folder
        }



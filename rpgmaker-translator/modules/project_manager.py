from utils.project import Project
from pathlib import Path


project = Project()

class ProjectManager:
    def __init__(self):
        self.BASEDIR = Path(__file__).resolve().parent.parent
        self.SEARCHWORKS = self.BASEDIR / "PlaceHere" 

        self.PROJECTS = self.BASEDIR / "Works"
        self.PROJECTS_TEMP = self.PROJECTS / "temp"

    def make_project(self, game_folder_name):
        GAME_FOLDER =  self.SEARCHWORKS /self.game_folder_name
        if project.exist(GAME_FOLDER):
            self.PROJECT_FOLDER = project.make_project_folder(foldername=game_folder_name)


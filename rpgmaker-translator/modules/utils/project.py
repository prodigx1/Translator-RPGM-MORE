from pathlib import Path
import json
import shutil

"""
Wrapper lib

"""

class Project:

    def __init__(self):
        self.BASEDIR = Path(__file__).resolve().parent.parent
        self.SEARCHWORKS = self.BASEDIR / "PlaceHere" 

        self.PROJECTS = self.BASEDIR / "projects"
        self.PROJECTS_TEMP = self.PROJECTS / "temp"

        

    def exist(item, notwork):
        if item.exists():
            return True
        else:
            if notwork is None:
                return False
            notwork()

    
    def make_project_folder(self, foldername):
        self.foldername = foldername
        project_folder = self.PROJECTS / foldername
        project_folder.mkdir(exists_ok=True)
        return project_folder
    

    def make_translations_folder(project_folder):
        TRANSLATION_FOLDER = project_folder / "translations"
        TRANSLATION_FOLDER.mkdir(exists_ok=True)
        return TRANSLATION_FOLDER
    
    def collect_game(self):
        print("a")

    #Não verifica a existenci da pasta data do jogo, e não entra, e nem pega todos os arquivos e manda pra temp
    def move_fortempfiles(self, game_foder):
        self.fold
        """try:
            shutil.move(archive_path, self.PROJECTS_TEMP)

        except Exception as e:
            print(e)
        """
    def out_tempfiles(self, destiny):
        for files in self.PROJECTS_TEMP.glob("*.json"):
            shutil.move(files, destiny)


    def make_project_file(path, name,  data):
        config_file = path / name
        config_file.write_text(json.dumps(data,indent=4, ensure_ascii=False), encoding="utf-8")



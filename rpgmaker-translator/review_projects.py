from pathlib import Path
import json
import shutil



class Projects:
    BASEDIR = Path(__file__).resolve().parent.parent
    SEARCHWORKS = BASEDIR / "PlaceHere" 

    PROJECTS = BASEDIR / "Works"
    PROJECTS_TEMP = PROJECTS / "temp"

    def __init__(self):
        self.project = {
            "folder-name": "",
           "exes": [],
           "exe-quantity": 0,
           "archives": [],
            "archives-quantity": 0

        } 


    def all_projects(self):
        name_projects = []
        for folder in self.SEARCHWORKS.iterdir():
            if folder.is_dir():
                name_projects.append(folder.name)
                
        return name_projects



    def MakeProject(self, name_folder):
        GameFolder = self.SEARCHWORKS / name_folder

        if GameFolder.exists():
            print("Game folder rached")
            self.project["folder-name"] = GameFolder.name
            
        else:
            print("Game folder dont exits")
            return

        # Procurar executáveis
        for file in GameFolder.glob("*.exe"):
            self.project["exes"].append(file.name)
            self.project["exe-quantity"] += 1
            print(f"{file.name} salvo!")

        # Guardar a pasta data separadamente
        DataFolder = GameFolder / "data"

        """ FUNÇÂO PRA VERIFICAR A EXISTENCIA E CRIAÇÂO DE UMA PASTA
        if DataFolder.exists():
            print("data folder is rached")

            for file in DataFolder.glob("*.json"):
                self.project["archives"].append(file.name)
                self.project["archives-quantity"] += 1

        # Garantir que a pasta temporária exista
        self.PROJECTS_TEMP.mkdir(exist_ok=True)
        """

        
        # Copiar arquivos para temp
        for file_name in self.project["archives"]:
            file_origem = DataFolder / file_name

            shutil.copy2(
                file_origem,
                self.PROJECTS_TEMP / file_name
            )

            print(f"{file_name} foi copiado para temp!")

        """ FUNÇÂO PRA CRIAR PASTA DO PROJETO.
        # Criar pasta do projeto
        self.PROJECT_FOLDER = (
            self.PROJECTS /
            self.project["folder-name"]
        )
        
        self.PROJECT_FOLDER.mkdir(exist_ok=True)

        """

        """ FUNÇÂO PARA CRIAR CONFIG.JSON
        # Criar config.json
        self.json_file = self.PROJECT_FOLDER / "config.json"

        self.json_file.write_text(
            json.dumps(
                self.project,
                indent=4,
                ensure_ascii=False
            ),
            encoding="utf-8"
        )

        """

        """ FUNÇÂO PRA CRIAR PASTA DE TRADUÇÔES.
        # Criar pasta translations
        self.folder_translations = (
            self.PROJECT_FOLDER /
            "translations"
        )

        self.folder_translations.mkdir(exist_ok=True)
        """


        """ FUNÇÂO PRA MOVER TODOS OS TEMP FILES PRA TRANSLATION DO PROJETO ATUAL.
        # Mover arquivos da temp para translations
        for file_name in self.project["archives"]:

            shutil.move(
                self.PROJECTS_TEMP / file_name,
                self.folder_translations / file_name
            )

            print(f"{file_name} enviado para translations!")

            """
        print("Projeto criado com sucesso!")
            
            
        
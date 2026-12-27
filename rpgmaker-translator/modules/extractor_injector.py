from util.extract import Extract
from pathlib import Path
import json


extract = Extract()

class CodeExtractor:

    def __init__(self, project, config):
        self.BASE_DIR = Path(__file__).parent.parent
        self.PROJECTS_FOLDER = self.BASE_DIR / "Works" 
        self.PROJECT = self.PROJECTS_FOLDER / project
    
        self.content = {"archive": {"texts":[]}}
        self.config = config

    def extract_texts(self):
        extract.verify_exist(self.PROJECT, "Pasta de projetos não existe.")

        self.TRANSLATIONS_FOLDER = self.PROJECT / "translations"
        extract.verify_exist(self.TRANSLATIONS_FOLDER, "Pasta de traduções não existente.")

        self.EXTRACTED_FOLDER = self.TRANSLATIONS_FOLDER.parent / "Extracted"
        self.EXTRACTED_FOLDER.mkdir(exist_ok=True)

        extract.open_translator_archive(self.TRANSLATIONS_FOLDER, self.content)
        extract.make_archives_with_translations(self.EXTRACTED_FOLDER, self.content)

        #colocar parte que escreve os arquivos no local certo aqui.


        return self.content

    def reinject_texts(self):
        self.EXTRACTED_FOLDER = self.PROJECT / "Extracted"

        extract.verify_exist(self.EXTRACTED_FOLDER, "Pasta de arquivos extraidos não encontrado")

        



        


        


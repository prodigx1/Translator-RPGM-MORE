
from util.extract import Extract
from pathlib import Path


class CodeExtractor:

    def __init__(self, project, config):
        self.BASE_DIR = Path(__file__).resolve().parent.parent

        self.PROJECTS_FOLDER = self.BASE_DIR / "projects"
        self.PROJECT = self.PROJECTS_FOLDER / project

        self.TRANSLATIONS_FOLDER = self.PROJECT / "translations"
        self.EXTRACTED_FOLDER = self.PROJECT / "Extracted"

        self.content = {}
        self.config = config

        self.extract = Extract(config)

    def extract_texts(self):

        # Verificar projeto
        if not self.extract.verify_exist(
            self.PROJECT,
            "Pasta de projetos não existe."
        ):
            return False

        # Verificar pasta de traduções
        if not self.extract.verify_exist(
            self.TRANSLATIONS_FOLDER,
            "Pasta de traduções não encontrada."
        ):
            return False

        # Criar pasta de extração
        self.EXTRACTED_FOLDER.mkdir(
            parents=True,
            exist_ok=True
        )

        # Limpar dados anteriores
        self.content.clear()

        # Extrair textos
        self.extract.open_translator_archive(
            self.TRANSLATIONS_FOLDER,
            self.content
        )

        # Salvar arquivos extraídos
        self.extract.make_archives_with_translations(
            self.EXTRACTED_FOLDER,
            self.content
        )

        return self.content

    def reinject_texts(self):

        # Verificar pasta do projeto
        if not self.extract.verify_exist(
            self.PROJECT,
            "Pasta de projetos não existe."
        ):
            return False

        # Verificar arquivos extraídos
        if not self.extract.verify_exist(
            self.EXTRACTED_FOLDER,
            "Pasta de arquivos extraídos não encontrada."
        ):
            return False

        # TODO:
        # 1. Ler arquivos extraídos.
        # 2. Localizar os arquivos originais.
        # 3. Substituir os parâmetros pelos textos traduzidos.
        # 4. Salvar os arquivos modificados.

        return True



        


        


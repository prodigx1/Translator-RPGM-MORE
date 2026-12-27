from rich import console
from rich import print

from interface.interface_helper import Menu
from interface.interface_helper import Helper




"""
Menu Texts Prints--

No logic, prints and show info for easy interface.
"""



class Interface:
    def __init__(self, config, lang):
        self.config  = config
        self.lang = lang

        self.Ih = Helper()
        

    def Main_Menu_Banner(self):
        self.Ih.clear()

        #Main Menu
        main_menu = Menu(Title=self.lang["title-text"], note=self.lang["title-note"])
        main_menu.add_option(self.lang["project-load-op"], callback=None)
        main_menu.add_option(self.lang["project-make-op"], callback=None)
        main_menu.add_option(self.lang["config-edit-op"], callback=None)
        main_menu.show()


    """
    
    Configurar interfaces abaixo 
    
    """
    def Config_Menu_interface(self):
        self.Ih.clear()

        config_menu = Menu(Title=self.lang["config-title"], note=self.lang["config-title-note"])
        config_menu.add_option(self.lang["config-option-default-language"],callback=None)
        config_menu.add_option(self.lang["config-option-expection-codes-reader"],callback=None)
        config_menu.add_option(self.lang["config-option-exception-name-file"],callback=None)
        config_menu.add_option(self.lang["config-option-default-translator-language"],callback=None)
        config_menu.show()




    """
    Carregar projetos existentes ABAIXO
    
    """


        #completos, apeans falta ligar  um ao outro e passar as iffnomrações suficientes pro codigo main

    def Project_factory_load_interface(self):
        self.Ih.clear()
        project_factory = Menu(Title=self.lang["project-factory-title"], note=self.lang["project-factory-title-note"])


        #lista os projetos para selecionar
        for item in self.config["projects-found"]:
            project_factory.add_option(item["name"], callback = "chamar selected_project")
        

    #função disparada apos selecionar um dos projetos na lista.
    #cria uma interface com as informações importadas de uma atualizaação do config_app.json/base.json
    def selected_projetc_interface(self, project_details):
        project_interface = Menu(Title=project_details["name"], note = project_details["note"])
        project_interface.add_option(self.lang["project-factory-option-extract-texts"], callback="do codigo principal")
        project_interface.add_option(self.lang["project-factory-option-reeinject-folder"], callback="do codigo principal")
        project_interface.add_option(self.lang["project-factory-option-patch-translator-files"], callback="do codigo principal")



    """
    Criar Projetos Interface
    
    """



    def Project_factory_new_interface(self):
        """
        project_interface = Menu(Title=self.lang["projects-factory-option-make-title"], note = self.lang["projects-factory-new-title-note"])
        for item in self.config["make-projects"]: #contem as pastas com conteudos ja verificados para poder extrair textos.
            project_interface.add_option(f"{self.lang[item.name_folder]} - self.lang[item.name_exe]", callback = )

        #1 apos emprimir todos as pastas de proejetos econtradoss, apos selecionar um deles voce ira passar as a referencia do projeto selecionado
        #para o codigo principal, que vai realizar a criação da pasta do projeto além das outras informações. 
        #     
        """



        #proxima etapas, ainda dentro do nicho de criar interfaces utilizando menu. focar nas interfaces "Criar projeto".
        #segunda grande etapa, agora so falta logica. criar/connectar com funções que tem uso real.
        #por ultimo, no codigo principal, organizar as dependencias e estrutura dos dicts/jsons de forma correta.
        #salvar as informações no decorrer do projeto.
        #criar um diagrama mostrando a cadeia de interfaces do projeto.




import json
from pathlib import Path
import os




class TranslatorHelper:

    def __init__(self, config):
        self.data = config
        
        self.BASE = Path(__file__).resolve().parent.parent
        self.LANGUAGES_FOLDER = self.BASE / "tr"
        self.choses_avalible = [] #lista de linguagens disponiveis e suas referencias em numeros.

    def folder_languages_exist(self):
        for item in self.LANGUAGES_FOLDER.iterdir():
            if item.is_dir():
                self.data["langs-folder"].append(item.name)
                self.data["langs-quantity"] += 1
        
    def take_ref_languages(self):
        for item in self.LANGUAGES_FOLDER.iterdir():
            if item.is_dir():
                interface_translation_file = item / "interface-1.json"
                with open(interface_translation_file, "r") as f:
                    data = json.load(f)
                    
                self.data["langs-ref"].append({item.name: data})

    def load_choses(self, print_list = False):
        number = 1
        for language in self.data["langs-ref"]:
            self.choses_avalible.append({"number": number, "language": language})
            number += 1
            
        if print_list:
            for item in self.choses_avalible:
                language_name = next(iter(item["language"]))
                print(f"{item['number']} - {language_name}")

    def return_language_by_number(self, number_selected = int):
        chosed = self.choses_avalible[number_selected - 1]["language"]
        language_data = next(iter(chosed.values()))


        #debug
        print(type(language_data))
        print(language_data)
        
        return language_data
    


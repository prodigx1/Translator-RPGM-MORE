from interface.interface_show import Interface
from interface.translator_helper import TranslatorHelper
from interface.interface_helper import Helper
from interface.interface_helper import Menu
from interface.jsonwrapper import jsonhelper


"""
Main Logic archive -- 
"""





js = jsonhelper()
Th = TranslatorHelper(config=js.data)
Ih = Helper()


chose = None


if js.data["default-lang"] == 0:
    Ih.clear()
    Th.folder_languages_exist()
    Th.take_ref_languages()
    
    print("Select Default language!")
    Th.load_choses(print_list=True)

    select = int(input("chose language: "))
    chose = Th.return_language_by_number(number_selected=select)
    
# Start:
Ih.clear()
interface = Interface(config=js.data, lang=chose)

#trocar pelo existente no interface_show
main_menu = Menu(Title=chose["title-text"], note=chose["title-note"])
main_menu.add_option(chose["project-load-op"], callback=None)
main_menu.add_option(chose["project-make-op"], callback=None)
main_menu.add_option(chose["config-edit-op"], callback=None)
main_menu.show()


#cll n ligados.
#connectar os callbacks q ja existme no   interface show.
#continuar criação do project_factory_new

#reconstruir data e hierarquia d e informmações do projeto.





def show_main_banner():
    print("MAIN-MENU")
    print("Load Project")
    print("Make Project")
    print("Config")
    chose =  int(input("Select: "))
    return chose

##MUDAR REFFRENCIA E A ESTRUTURA VAI MUDAR COMPLTAMNTE. de data.
def load_project_interface_selec(data):
    print("Chose one Project already exists")
    number  = 0
    choses_list = {}
    for item in data:
        choses_list[number] = item["projects-ref"]
        print(f"{choses_list[number]} - {choses_list[number][item]}")
        number += 1

    chose = int(input("Chose one project: "))
    return choses_list[chose]
            

def option_project_select(project_chosed):
    print(f"Options to project {project_chosed['name']}")
    print("extract texts")
    print("reinject texts in original archive")
    print("make zip with information.")
    print("delete.")

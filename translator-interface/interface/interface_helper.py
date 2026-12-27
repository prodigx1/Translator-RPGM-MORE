import os


class Helper:

    def clear(self):
        os.system("cls" if os.name == "nt" else "clear")




class Menu:
    def __init__(self, Title = "", note = ""):
        self.title = Title
        self.note = note
        self.options = []

    def add_option(self, name, callback):
        self.options.append((name, callback))


    def show(self):
        print(self.title)

        for i, (text, _) in enumerate(self.options, start=1):
            print(f"{i} - {text}")

        while True:
            try:

                choice = int(input(">> "))
                if 1 <= choice <= len(self.options):
                    _, callback = self.options[choice - 1]
                    callback()
                    break

            except Exception as e:
                print(e)


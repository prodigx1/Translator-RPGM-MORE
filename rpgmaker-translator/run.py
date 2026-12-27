from modules.utils.project import Projects
from  modules.utils.extract import Archives
from modules.utils.config  import Config


project = Projects()
project.MakeProject(name_folder="NtrLa")

config = Config()
configs = config.Read()

archive = Archives(project="NtrLa",  config=configs)
archive.extract_texts()
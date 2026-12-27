##### Manipulação de arquivos/pastas:

    class PathManipular:

        def copy(origem, destino):
        def verificar_existencia(destino, arquivo = false, pasta = true)

        def criar_pasta(destino)
        def criar_arquivo(nome, com_texto = false, texto = false)

        def apagar(destino)

#### CarregarConfigurações e jsons:

    class JsonManager:
        def Ler(destino):
        def escrever(destino, conteudo):


#### ExtrairTextos RPGM: 
    class ExtractInjector:
        self.config = "carregar as preferencias"
        self.path = caminho

        def extract_all(self):
            #segue o caminho até os arquivos e retorna tudo em array. contem: TextoOrigem, Caminho até texto, nome do  arquivo.

        def inject_all(self, data: de preferencia return jsonn né):
            #encontra o texto de origem e compara  com a data, se for o mesmo trocar para o "new_text" preesente na data.
            # data e um array de dicts.

import os


class Config:

    NOME = "Cyron"
    VERSAO = "1.0"

    PASTA_RAIZ = os.path.dirname(os.path.abspath(__file__))

    PASTA_ARQUIVOS = os.path.join(PASTA_RAIZ, "arquivos")
    PASTA_BACKUP = os.path.join(PASTA_RAIZ, "backup")
    PASTA_LOGS = os.path.join(PASTA_RAIZ, "logs")

    ARQUIVO_MEMORIA = os.path.join(PASTA_RAIZ, "memoria.json")
    ARQUIVO_CONHECIMENTO = os.path.join(PASTA_RAIZ, "conhecimento.json")

    MEMORIA_CURTA_MAX = 20
    HISTORICO_MAX = 100

    EXTENSOES_SUPORTADAS = [
        ".txt",
        ".md",
        ".json"
    ]

    DEBUG = True

    @staticmethod
    def criar_pastas():
        for pasta in (
            Config.PASTA_ARQUIVOS,
            Config.PASTA_BACKUP,
            Config.PASTA_LOGS,
        ):
            os.makedirs(pasta, exist_ok=True)

    @staticmethod
    def status():
        return {
            "nome": Config.NOME,
            "versao": Config.VERSAO,
            "debug": Config.DEBUG,
            "pastas": {
                "arquivos": Config.PASTA_ARQUIVOS,
                "backup": Config.PASTA_BACKUP,
                "logs": Config.PASTA_LOGS
            }
        }
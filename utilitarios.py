import os
import json
from datetime import datetime


class Utilitarios:

    @staticmethod
    def existe(caminho):
        return os.path.exists(caminho)

    @staticmethod
    def criar_pasta(pasta):
        if not os.path.exists(pasta):
            os.makedirs(pasta)

    @staticmethod
    def ler_texto(arquivo):
        try:
            with open(arquivo, "r", encoding="utf-8") as f:
                return f.read()
        except:
            return ""

    @staticmethod
    def escrever_texto(arquivo, texto):
        with open(arquivo, "w", encoding="utf-8") as f:
            f.write(texto)

    @staticmethod
    def ler_json(arquivo):
        try:
            with open(arquivo, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return {}

    @staticmethod
    def salvar_json(arquivo, dados):
        with open(arquivo, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)

    @staticmethod
    def horario():
        return str(datetime.now())

    @staticmethod
    def limpar_texto(texto):
        texto = texto.lower()

        simbolos = [
            ".", ",", ";", ":",
            "!", "?", "(", ")",
            "[", "]", "{", "}",
            "\"", "'", "\n", "\t"
        ]

        for s in simbolos:
            texto = texto.replace(s, " ")

        while "  " in texto:
            texto = texto.replace("  ", " ")

        return texto.strip()

    @staticmethod
    def separar_palavras(texto):
        return Utilitarios.limpar_texto(texto).split()

    @staticmethod
    def juntar(lista):
        return " ".join(lista)

    @staticmethod
    def status():
        return {
            "python": True,
            "hora": True
        }
import json
import os


class Vocabulario:

    def __init__(self):

        self.arquivo = "vocabulario.json"

        self.palavras = {}

        self.carregar()

    # ===========================================

    def carregar(self):

        if not os.path.exists(self.arquivo):

            self.salvar()

            return

        try:

            with open(

                self.arquivo,

                "r",

                encoding="utf-8"

            ) as arquivo:

                self.palavras = json.load(arquivo)

        except:

            self.palavras = {}

    # ===========================================

    def salvar(self):

        with open(

            self.arquivo,

            "w",

            encoding="utf-8"

        ) as arquivo:

            json.dump(

                self.palavras,

                arquivo,

                indent=4,

                ensure_ascii=False

            )

    # ===========================================

    def adicionar(self, palavra):

        palavra = palavra.lower().strip()

        if palavra == "":

            return

        if palavra not in self.palavras:

            self.palavras[palavra] = {

                "frequencia": 1,

                "categoria": "desconhecida"

            }

        else:

            self.palavras[palavra]["frequencia"] += 1

        self.salvar()

    # ===========================================

    def aprender_texto(self, texto):

        texto = texto.lower()

        simbolos = [

            ".", ",", ";", ":", "!", "?",
            "(", ")", "[", "]", "{", "}",
            "\"", "'", "\n", "\t"

        ]

        for simbolo in simbolos:

            texto = texto.replace(simbolo, " ")

        while "  " in texto:

            texto = texto.replace("  ", " ")

        for palavra in texto.split():

            self.adicionar(palavra)

    # ===========================================

    def conhece(self, palavra):

        return palavra.lower() in self.palavras

    # ===========================================

    def frequencia(self, palavra):

        palavra = palavra.lower()

        if palavra not in self.palavras:

            return 0

        return self.palavras[palavra]["frequencia"]

    # ===========================================

    def definir_categoria(

        self,

        palavra,

        categoria

    ):

        palavra = palavra.lower()

        if palavra not in self.palavras:

            return

        self.palavras[palavra]["categoria"] = categoria

        self.salvar()

    # ===========================================

    def categoria(self, palavra):

        palavra = palavra.lower()

        if palavra not in self.palavras:

            return None

        return self.palavras[palavra]["categoria"]

    # ===========================================

    def remover(self, palavra):

        palavra = palavra.lower()

        if palavra in self.palavras:

            del self.palavras[palavra]

            self.salvar()

    # ===========================================

    def quantidade(self):

        return len(self.palavras)

    # ===========================================

    def listar(self):

        return sorted(

            self.palavras.keys()

        )

    # ===========================================

    def mais_frequentes(

        self,

        quantidade=20

    ):

        lista = sorted(

            self.palavras.items(),

            key=lambda x: x[1]["frequencia"],

            reverse=True

        )

        return lista[:quantidade]

    # ===========================================

    def limpar(self):

        self.palavras = {}

        self.salvar()

    # ===========================================

    def status(self):

        return {

            "palavras":

                self.quantidade(),

            "arquivo":

                self.arquivo

        }
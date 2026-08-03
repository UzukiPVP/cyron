import os

class Aprendizado:

    def __init__(self, cerebro):

        self.cerebro = cerebro
        self.pasta = "arquivos"

        if not os.path.exists(self.pasta):

            os.makedirs(self.pasta)

    def listar_arquivos(self):

        arquivos = []

        for nome in os.listdir(self.pasta):

            caminho = os.path.join(self.pasta, nome)

            if os.path.isfile(caminho):

                arquivos.append(nome)

        return arquivos

    def aprender(self):

        arquivos = self.listar_arquivos()

        if not arquivos:

            print("Nenhum arquivo para aprender.")
            return

        for nome in arquivos:

            caminho = os.path.join(self.pasta, nome)

            print("Lendo:", nome)

            try:

                with open(caminho, "r", encoding="utf-8") as f:

                    texto = f.read()

                self.cerebro.aprender(texto)

                print("Aprendido!")

            except Exception as erro:

                print("Erro:", erro)

    # ===========================================

    def ler_arquivo(self, caminho):

        try:

            with open(

                caminho,

                "r",

                encoding="utf-8"

            ) as arquivo:

                return arquivo.read()

        except:

            return ""

    # ===========================================

    def limpar(self, texto):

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

        return texto.strip()

    # ===========================================

    def palavras(self, texto):

        texto = self.limpar(texto)

        return texto.split()

    # ===========================================

    def frases(self, texto):

        texto = texto.replace("!", ".")

        texto = texto.replace("?", ".")

        texto = texto.replace(";", ".")

        return texto.split(".")

    # ===========================================

    def aprender_palavras(self, texto):

        contador = 0

        for palavra in self.palavras(texto):

            if len(palavra) < 2:

                continue

            if not self.cerebro.conhece(palavra):

                self.cerebro.aprender(

                    palavra,

                    f"Conheço a palavra '{palavra}'."

                )

                contador += 1

        return contador

    # ===========================================

    def aprender_frases(self, texto):

        contador = 0

        for frase in self.frases(texto):

            frase = frase.strip()

            if len(frase) < 5:

                continue

            chave = frase.split()[0].lower()

            if not self.cerebro.conhece(chave):

                self.cerebro.aprender(

                    chave,

                    frase

                )

                contador += 1

        return contador

    # ===========================================

    def estudar(self, caminho):

        texto = self.ler_arquivo(caminho)

        if texto == "":

            return 0

        total = 0

        total += self.aprender_palavras(texto)

        total += self.aprender_frases(texto)

        return total

    # ===========================================

    def aprender(self):

        total = 0

        for arquivo in self.listar_arquivos():

            total += self.estudar(arquivo)

        return total

    # ===========================================

    def aprender_texto(self, texto):

        total = 0

        total += self.aprender_palavras(texto)

        total += self.aprender_frases(texto)

        return total

    # ===========================================

    def aprender_pasta(self, pasta):

        if not os.path.exists(pasta):

            return 0

        antiga = self.pasta

        self.pasta = pasta

        total = self.aprender()

        self.pasta = antiga

        return total  
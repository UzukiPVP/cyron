import re


class Interpretador:

    def __init__(self):

        self.pontuacoes = [

            ".", ",", ";", ":", "!", "?",
            "(", ")", "[", "]", "{", "}",
            "\"", "'", "\n", "\t"

        ]

    # ===========================================

    def limpar(self, texto):

        texto = texto.lower()

        for simbolo in self.pontuacoes:

            texto = texto.replace(simbolo, " ")

        while "  " in texto:

            texto = texto.replace("  ", " ")

        return texto.strip()

    # ===========================================

    def separar_palavras(self, texto):

        texto = self.limpar(texto)

        if texto == "":

            return []

        return texto.split()

    # ===========================================

    def separar_frases(self, texto):

        texto = texto.replace("!", ".")

        texto = texto.replace("?", ".")

        texto = texto.replace(";", ".")

        frases = []

        for frase in texto.split("."):

            frase = frase.strip()

            if frase != "":

                frases.append(frase)

        return frases

    # ===========================================

    def encontrar_numeros(self, texto):

        numeros = []

        encontrados = re.findall(r"\d+", texto)

        for numero in encontrados:

            try:

                numeros.append(int(numero))

            except:

                pass

        return numeros

    # ===========================================

    def palavras_repetidas(self, palavras):

        repetidas = {}

        for palavra in palavras:

            repetidas[palavra] = repetidas.get(palavra, 0) + 1

        return repetidas

    # ===========================================

    def tamanho_medio(self, palavras):

        if len(palavras) == 0:

            return 0

        total = 0

        for palavra in palavras:

            total += len(palavra)

        return total / len(palavras)

    # ===========================================

    def maiores_palavras(self, palavras):

        lista = sorted(

            palavras,

            key=len,

            reverse=True

        )

        return lista[:10]

    # ===========================================

    def menores_palavras(self, palavras):

        lista = sorted(

            palavras,

            key=len

        )

        return lista[:10]

    # ===========================================

    def analisar(self, texto):

        palavras = self.separar_palavras(texto)

        frases = self.separar_frases(texto)

        return {

            "texto_original": texto,

            "texto_limpo": self.limpar(texto),

            "palavras": palavras,

            "frases": frases,

            "quantidade_palavras": len(palavras),

            "quantidade_frases": len(frases),

            "numeros": self.encontrar_numeros(texto),

            "repetidas": self.palavras_repetidas(palavras),

            "tamanho_medio": self.tamanho_medio(palavras),

            "maiores_palavras": self.maiores_palavras(palavras),

            "menores_palavras": self.menores_palavras(palavras)

        }

    # ===========================================

    def resumo(self, texto):

        analise = self.analisar(texto)

        return (

            f"Palavras: {analise['quantidade_palavras']}\n"

            f"Frases: {analise['quantidade_frases']}\n"

            f"Números: {len(analise['numeros'])}"

        )
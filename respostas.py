import random


class Respostas:

    def __init__(self):

        self.cumprimentos = {

            "oi",
            "olá",
            "ola",
            "opa",
            "eai",
            "e",
            "fala",
            "salve",
            "bom",
            "boa"

        }

        self.despedidas = {

            "tchau",
            "adeus",
            "falou",
            "fui",
            "até"

        }

        self.afirmacoes = {

            "sim",
            "claro",
            "com certeza",
            "obviamente"

        }

        self.negacoes = {

            "não",
            "nao",
            "jamais"

        }

        self.respostas_cumprimento = [

            "Olá!",
            "Oi!",
            "E aí!",
            "Opa!",
            "Prazer em conversar com você!",
            "Como você está?"

        ]

        self.respostas_despedida = [

            "Até logo!",
            "Tchau!",
            "Foi um prazer conversar.",
            "Até a próxima!",
            "Nos vemos depois."

        ]

        self.respostas_desconhecidas = [

            "Ainda não aprendi isso.",
            "Pode me ensinar?",
            "Não tenho conhecimento sobre isso ainda.",
            "Ainda estou aprendendo.",
            "Não sei responder essa pergunta."

        ]

    # =========================================

    def escolher(self, lista):

        return random.choice(lista)

    # =========================================

    def eh_cumprimento(self, palavras):

        for palavra in palavras:

            if palavra in self.cumprimentos:

                return True

        return False

    # =========================================

    def eh_despedida(self, palavras):

        for palavra in palavras:

            if palavra in self.despedidas:

                return True

        return False

    # =========================================

    def responder(self, analise, cerebro):

        palavras = analise["palavras"]

        if self.eh_cumprimento(palavras):

            return self.escolher(

                self.respostas_cumprimento

            )

        if self.eh_despedida(palavras):

            return self.escolher(

                self.respostas_despedida

            )

        respostas = []

        for palavra in palavras:

            resposta = cerebro.procurar(palavra)

            if resposta:

                respostas.append(resposta)

        if len(respostas) > 0:

            return "\n".join(respostas)

        return self.escolher(

            self.respostas_desconhecidas

        )

    # =========================================

    def adicionar_cumprimento(self, palavra):

        self.cumprimentos.add(

            palavra.lower()

        )

    # =========================================

    def adicionar_despedida(self, palavra):

        self.despedidas.add(

            palavra.lower()

        )

    # =========================================

    def adicionar_resposta_desconhecida(

        self,

        resposta

    ):

        self.respostas_desconhecidas.append(

            resposta

        )

    # =========================================

    def quantidade_cumprimentos(self):

        return len(

            self.cumprimentos

        )

    # =========================================

    def quantidade_despedidas(self):

        return len(

            self.despedidas

        )

    # =========================================

    def status(self):

        return {

            "cumprimentos":

                self.quantidade_cumprimentos(),

            "despedidas":

                self.quantidade_despedidas(),

            "respostas_desconhecidas":

                len(self.respostas_desconhecidas)

        }
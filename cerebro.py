# ==========================================================
# CYRON
# CÉREBRO v1.0
# ==========================================================

import json
import os
from datetime import datetime


class Cerebro:

    def __init__(self):

        self.nome = "Cyron"
        self.versao = "1.0"

        self.arquivo_conhecimento = "conhecimento.json"

        self.conhecimento = {}

        self.memoria_curta = []

        self.estatisticas = {

            "mensagens_recebidas": 0,
            "pesquisas": 0,
            "aprendizados": 0,
            "respostas": 0,
            "inicio": str(datetime.now())

        }

        self.carregar()

    # ==================================================

    def carregar(self):

        if not os.path.exists(self.arquivo_conhecimento):

            self.salvar()

            return

        try:

            with open(
                self.arquivo_conhecimento,
                "r",
                encoding="utf-8"
            ) as arquivo:

                dados = json.load(arquivo)

            self.conhecimento = dados

        except:

            self.conhecimento = {}

    # ==================================================

    def salvar(self):

        with open(

            self.arquivo_conhecimento,

            "w",

            encoding="utf-8"

        ) as arquivo:

            json.dump(

                self.conhecimento,

                arquivo,

                indent=4,

                ensure_ascii=False

            )

    # ==================================================

    def aprender(self, chave, valor):

        # CORRIGIDO: Removido o caractere de Tabulação (TAB) invisível que causava erro de indentação
        chave = chave.lower().strip()

        valor = valor.strip()

        if chave == "":

            return

        self.conhecimento[chave] = {

            "valor": valor,

            "aprendido_em": str(datetime.now()),

            "acessos": 0

        }

        self.estatisticas["aprendizados"] += 1

        self.salvar()

    # ==================================================

    def procurar(self, chave):

        self.estatisticas["pesquisas"] += 1

        chave = chave.lower()

        if chave in self.conhecimento:

            self.conhecimento[chave]["acessos"] += 1

            return self.conhecimento[chave]["valor"]

        return None

    # ==================================================

    def conhece(self, chave):

        return chave.lower() in self.conhecimento

    # ==================================================

    def adicionar_memoria(self, frase):

        self.memoria_curta.append(frase)

        if len(self.memoria_curta) > 20:

            self.memoria_curta.pop(0)

    # ==================================================

    def limpar_texto(self, texto):

        texto = texto.lower()

        simbolos = [

            ",",
            ".",
            ";",
            ":",
            "!",
            "?",
            "(",
            ")",
            "[",
            "]",
            "{",
            "}",
            "\"",
            "'",
            "\n"

        ]

        for simbolo in simbolos:

            texto = texto.replace(simbolo, "")

        return texto.strip()

    # ==================================================

    def separar_palavras(self, frase):

        frase = self.limpar_texto(frase)

        palavras = frase.split()

        resultado = []

        for palavra in palavras:

            if palavra != "":

                resultado.append(palavra)

        return resultado

    # ==================================================

    def analisar(self, frase):

        self.estatisticas["mensagens_recebidas"] += 1

        self.adicionar_memoria(frase)

        palavras = self.separar_palavras(frase)

        analise = {

            "frase": frase,

            "palavras": palavras,

            "quantidade": len(palavras),

            "conhecidas": [],

            "desconhecidas": []

        }

        for palavra in palavras:

            if self.conhece(palavra):

                analise["conhecidas"].append(palavra)

            else:

                analise["desconhecidas"].append(palavra)

        return analise

    # ==================================================

    def pensar(self, frase):

        analise = self.analisar(frase)

        respostas = []

        for palavra in analise["conhecidas"]:

            resposta = self.procurar(palavra)

            if resposta:

                respostas.append(resposta)

        self.estatisticas["respostas"] += 1

        if len(respostas) == 0:

            return {

                "tipo": "desconhecido",

                "texto": "Ainda não aprendi isso.",

                "analise": analise

            }

        return {

            "tipo": "conhecimento",

            "texto": "\n".join(respostas),

            "analise": analise

        }

    # ==================================================

    def quantidade_conhecimento(self):

        return len(self.conhecimento)

    # ==================================================

    def listar_conhecimento(self):

        return list(self.conhecimento.keys())

    # ==================================================

    def memoria(self):

        return self.memoria_curta

    # ==================================================

    def status(self):

        return {

            "nome": self.nome,

            "versao": self.versao,

            "conhecimento": len(self.conhecimento),

            "memoria_curta": len(self.memoria_curta),

            "estatisticas": self.estatisticas

        }

    # ==================================================

    def reiniciar_memoria(self):

        self.memoria_curta = []

    # ==================================================

    def apagar_conhecimento(self):

        self.conhecimento = {}

        self.salvar()


# ==================================================
# TESTE DO MÓDULO
# ==================================================

if __name__ == "__main__":

    print("=" * 50)
    print("TESTANDO CÉREBRO...")
    print("=" * 50)

    cerebro = Cerebro()

    print("✅ Arquivo carregado com sucesso!")
    print("✅ Classe criada com sucesso!")
    print("✅ Conhecimento:", cerebro.quantidade_conhecimento())
    # CORRIGIDO: Removido a letra "j" que quebrava o script
    print("✅ Funcionou!")

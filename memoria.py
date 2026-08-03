import json
import os
from datetime import datetime


class Memoria:

    def __init__(self):
        self.arquivo = "memoria.json"
        self.dados = {
            "curta": [],
            "longa": {},
            "historico": [],
            "preferencias": {},
            "estatisticas": {
                "lembrancas": 0,
                "consultas": 0,
                "esquecimentos": 0,
                "inicio": str(datetime.now())
            }
        }
        self.carregar()

    def carregar(self):
        if not os.path.exists(self.arquivo):
            self.salvar()
            return

        try:
            with open(self.arquivo, "r", encoding="utf-8") as f:
                self.dados = json.load(f)
        except:
            self.salvar()

    def salvar(self):
        with open(self.arquivo, "w", encoding="utf-8") as f:
            json.dump(
                self.dados,
                f,
                indent=4,
                ensure_ascii=False
            )

    def guardar(self, chave, valor):
        self.dados["longa"][chave] = {
            "valor": valor,
            "criado": str(datetime.now()),
            "acessos": 0
        }
        self.dados["estatisticas"]["lembrancas"] += 1
        self.salvar()

    def lembrar(self, chave):
        self.dados["estatisticas"]["consultas"] += 1

        if chave not in self.dados["longa"]:
            return None

        self.dados["longa"][chave]["acessos"] += 1
        self.salvar()

        return self.dados["longa"][chave]["valor"]

    def esquecer(self, chave):
        if chave in self.dados["longa"]:
            del self.dados["longa"][chave]
            self.dados["estatisticas"]["esquecimentos"] += 1
            self.salvar()

    def adicionar_memoria_curta(self, texto):
        self.dados["curta"].append(texto)

        if len(self.dados["curta"]) > 20:
            self.dados["curta"].pop(0)

    def limpar_memoria_curta(self):
        self.dados["curta"].clear()

    def adicionar_conversa(self, usuario, resposta):
        self.dados["historico"].append({
            "usuario": usuario,
            "cyron": resposta,
            "horario": str(datetime.now())
        })

        if len(self.dados["historico"]) > 100:
            self.dados["historico"].pop(0)

        self.salvar()

    def definir_preferencia(self, chave, valor):
        self.dados["preferencias"][chave] = valor
        self.salvar()

    def obter_preferencia(self, chave):
        return self.dados["preferencias"].get(chave)

    def listar_conhecimento(self):
        return self.dados["longa"]

    def listar_historico(self):
        return self.dados["historico"]

    def listar_preferencias(self):
        return self.dados["preferencias"]

    def quantidade_memoria_curta(self):
        return len(self.dados["curta"])

    def quantidade_conhecimento(self):
        return len(self.dados["longa"])

    def quantidade_historico(self):
        return len(self.dados["historico"])

    def limpar_historico(self):
        self.dados["historico"].clear()
        self.salvar()

    def apagar_tudo(self):
        self.dados = {
            "curta": [],
            "longa": {},
            "historico": [],
            "preferencias": {},
            "estatisticas": {
                "lembrancas": 0,
                "consultas": 0,
                "esquecimentos": 0,
                "inicio": str(datetime.now())
            }
        }
        self.salvar()

    def status(self):
        return {
            "memoria_curta": self.quantidade_memoria_curta(),
            "memoria_longa": self.quantidade_conhecimento(),
            "historico": self.quantidade_historico(),
            "preferencias": len(self.dados["preferencias"]),
            "estatisticas": self.dados["estatisticas"]
        }
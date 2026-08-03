from config import Config
from cerebro import Cerebro
from memoria import Memoria
from aprendizado import Aprendizado
from interpretador import Interpretador
from respostas import Respostas
from vocabulario import Vocabulario
from utilitarios import Utilitarios


def iniciar():

    print("=" * 60)
    print(f"{Config.NOME} v{Config.VERSAO}")
    print("=" * 60)

    Config.criar_pastas()

    cerebro = Cerebro()
    memoria = Memoria()
    interpretador = Interpretador()
    respostas = Respostas()
    vocabulario = Vocabulario()
    aprendizado = Aprendizado(cerebro)

    print("Todos os módulos foram carregados.")
    print()

    aprendidas = aprendizado.aprender()

    if aprendidas > 0:
        print(f"Foram aprendidas {aprendidas} informações.")
    else:
        print("Nenhum arquivo novo para aprender.")

    print()
    print("Cyron iniciada com sucesso!")
    print("Digite 'sair' para encerrar.")
    print()
    
    while True:

        usuario = input("Você: ").strip()

        if usuario.lower() == "/apr":
            aprendizado.aprender()
            continue

        if usuario.lower() == "/arquivos":
            arquivos = aprendizado.listar_arquivos()

            if len(arquivos) == 0:
                print("Cyron: Nenhum arquivo encontrado.")
            else:
                print("Cyron: Arquivos encontrados:")
                for arquivo in arquivos:
                    print("-", arquivo)

            print()
            continue

        if usuario == "":
            continue

        if usuario.lower() == "sair":
            print("Cyron: Até logo!")
            break

        vocabulario.aprender_texto(usuario)

        memoria.adicionar_memoria_curta(usuario)

        analise = interpretador.analisar(usuario)

        resposta = respostas.responder(
            analise,
            cerebro
        )

        memoria.adicionar_conversa(
            usuario,
            resposta
        )

        print("Cyron:", resposta)
        print()


if __name__ == "__main__":

    try:

        iniciar()

    except KeyboardInterrupt:

        print("\n\nCyron encerrada.")

    except Exception as erro:

        print("\nERRO NA CYRON")
        print(type(erro).__name__)
        print(erro)
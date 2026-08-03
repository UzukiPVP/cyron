# =====================================================
# CYRON - TESTADOR DE MÓDULOS
# =====================================================

import importlib

MODULOS = [

    ("cerebro", "Cerebro"),
    ("memoria", "Memoria"),
    ("aprendizado", "Aprendizado"),
    ("interpretador", "Interpretador"),
    ("respostas", "Respostas"),
    ("vocabulario", "Vocabulario"),
    ("utilitarios", "Utilitarios")

]

print("=" * 50)
print("        TESTADOR DA CYRON")
print("=" * 50)

total = 0
ok = 0

for nome_modulo, nome_classe in MODULOS:

    total += 1

    try:

        modulo = importlib.import_module(nome_modulo)

        getattr(modulo, nome_classe)

        print(f"✅ {nome_modulo}.py")

        ok += 1

    except Exception as erro:

        print(f"❌ {nome_modulo}.py")

        print("   ", type(erro).__name__)

        print("   ", erro)

print("=" * 50)
print(f"Módulos funcionando: {ok}/{total}")
print("=" * 50)

if ok == total:

    print("🎉 TODOS OS MÓDULOS ESTÃO FUNCIONANDO!")

else:

    print("⚠ EXISTEM MÓDULOS COM ERRO.")
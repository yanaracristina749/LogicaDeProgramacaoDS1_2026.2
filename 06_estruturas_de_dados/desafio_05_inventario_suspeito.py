"""
DESAFIO 05: O INVENTÁRIO SUSPEITO DO LABORATÓRIO
Disciplina: Lógica de Programação com Python

RELATÓRIO DA INVESTIGAÇÃO:
Elimine duplicatas usando conjuntos (set) e previna o erro KeyError em dicionários
usando o método .get().

SUA MISSÃO:
1. Obtenha a lista de itens únicos a partir de uma lista com duplicatas.
2. Consulte chaves no dicionário de forma segura sem quebrar o programa.
"""

# TODO: Desenvolva o algoritmo abaixo:

# Lista de itens com duplicatas
itens = ["Mouse", "Teclado", "Mouse", "Monitor", "Teclado", "CPU"]
itens_unicos = set(itens)
print("Itens únicos:", itens_unicos)
inventario = {
    "Mouse": 10,
    "Teclado": 5,
    "Monitor": 3,
    "CPU": 2
}
print("Quantidade de Mouse:", inventario.get("Mouse", 0))
print("Quantidade de Impressora:", inventario.get("Impressora", 0))

"""
EXERCÍCIO 04: Conjuntos (Set) de Disciplinas
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie 2 sets de estudantes (alunos_web e alunos_banco).
Calcule e imprima a Interseção (&) e a Diferença (-).
"""

# TODO: Desenvolva o algoritmo abaixo:

alunos_web = {"Maria", "Ana", "João"}
alunos_banco = {"Gabrielle", "Matheus", "Helena"}

intersecao = alunos_web & alunos_banco
diferenca = alunos_web - alunos_banco

print("Alunos nas duas disciplinas:", intersecao)
print("Alunos apenas em Web:", diferenca)

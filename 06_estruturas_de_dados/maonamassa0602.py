# TODO: Crie a matriz 2x2 e calcule a soma
matriz = [
    [0, 0],
    [0, 0]
]

# Escreva a lógica de soma aqui
matriz = [
    [1, 2],
    [3, 4]
]
soma = 0
for linha in matriz:
    for numero in linha:
        soma += numero
print("Soma dos elementos:", soma)

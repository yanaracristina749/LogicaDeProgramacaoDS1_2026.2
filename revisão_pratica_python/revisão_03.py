n = int(input("Digite quantas peças:"))
for i in range(n):
    peso = float(input("Digite o peso das peças:"))
    if i == 0:
        menor = peso
        maior = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print("peça mais pesada:", maior)
print("peça menos pesada:", menor)
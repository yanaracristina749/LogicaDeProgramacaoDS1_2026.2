
total = 0
while True:
    preco = float(input("Digite o preço do item (negativo para encerrar): R$ "))
    if preco < 0:
        break
    quantidade = int(input("Digite a quantidade: "))
    total = total + (preco * quantidade)
desconto = 0
if total > 200:
    desconto = total * 0.10
valor_final = total - desconto

print(f"Valor bruto: R$ {total:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Valor final a pagar: R$ {valor_final:.2f}")

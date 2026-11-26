def calcular_frete(distancia, tipo_cliente):
    frete = distancia * 0.50
    if distancia > 100:
        frete += 15
    if tipo_cliente.upper() == "VIP":
     frete = frete * 0.80
    return frete 

distancia = float(input("Digite a distância em km:"))
tipo_cliente = input("Digite o tipo de cliente (Padrã ou VIP):")
valor_final = calcular_frete(distancia, tipo_cliente)

print(f"O valor do frete é: R$ {valor_final:.2f}")
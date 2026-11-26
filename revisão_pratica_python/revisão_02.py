soma = 0
quantidade = 0
perigo = 0
temperatura = float(input("Digite a temperatura (-99 para parar):"))
while temperatura != -99:
    soma += temperatura
    quantidade += 1
    if temperatura > 35:
        perigo += 1
temperatura = float(input("Digite a temperatura (-99 para parar):"))
if quantidade > 0:
    media = soma / quantidade

    print(f"Temperatura média: {media:.2f} °C")
    print(f"Temperaturas acima de 35°C {perigo}")
else:
    print("Nenhuma temperatura foi registrada.")    

def avaliar_imc(peso, altura):
    imc = peso / (altura * altura)

    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Normal"
    elif imc < 30:
        return "Sobrepeso"
    elif imc < 35:
        return "Obesidade grau I"
    elif imc < 40:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III"
normais = 0

while True:
    nome = input("Digite o nome do atleta (FIM para encerrar): ")
    if nome.upper() == "FIM":
        break
    peso = float(input("Digite o peso em kg: "))
    altura = float(input("Digite a altura em metros: "))
    classificacao = avaliar_imc(peso, altura)
    print(f"Classificação de {nome}: {classificacao}")
    if classificacao == "Normal":
        normais = normais + 1
        
print(f"Quantidade de atletas na categoria Normal: {normais}")


def calcular_juros(valor_inicial, taxa_mensal, meses):
    saldo = valor_inicial

    for mes in range(1, meses + 1):
        saldo = saldo + (saldo * taxa_mensal / 100)

        print(f"Saldo do mês {mes}: R$ {saldo:.2f}")

        if saldo >= valor_inicial * 2:
            print("Meta Atingida antecipadamente!")
            break


valor = float(input("Digite o valor inicial: R$ "))
taxa = float(input("Digite a taxa de juros mensal (%): "))
meses = int(input("Digite o número de meses: "))

calcular_juros(valor, taxa, meses)

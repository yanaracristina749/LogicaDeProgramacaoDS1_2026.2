
def sacar(saldo, valor):
    if valor <= 0:
        print("Valor de saque inválido!")
        return saldo
    if valor % 10 != 0:
        print("O saque deve ser múltiplo de 10!")
        return saldo
    if valor > saldo:
        print("Erro: saldo insuficiente!")
        return saldo
    saldo = saldo - valor
    print("Saque aprovado!")
    restante = valor
    for nota in [50, 20, 10]:
        quantidade = restante // nota
        restante = restante % nota
        if quantidade > 0:
            print(f"Notas de R$ {nota}: {quantidade}")
    return saldo
saldo = 0

while True:
    print("\n===== CAIXA ELETRÔNICO =====")
    print("1 - Depositar")
    print("2 - Sacar")
    print("3 - Consultar Saldo")
    print("4 - Sair")
    opcao = input("Escolha uma opção: ")
    if opcao == "1":
        valor = float(input("Digite o valor do depósito: R$ "))
        if valor > 0:
            saldo = saldo + valor
            print("Depósito realizado!")
        else:
            print("Valor de depósito inválido!")
    elif opcao == "2":
        valor = int(input("Digite o valor do saque: R$ "))
        saldo = sacar(saldo, valor)
    elif opcao == "3":
        print(f"Saldo atual: R$ {saldo:.2f}")
    elif opcao == "4":
        print("Obrigado por utilizar o caixa eletrônico!")
        break
    else:
        print("Opção inválida! Tente novamente.")

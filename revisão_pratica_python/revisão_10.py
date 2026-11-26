
def calcular_inss(salario_bruto):
    if salario_bruto <= 2000:
        return salario_bruto * 0.08
    elif salario_bruto <= 4000:
        return salario_bruto * 0.10
    else:
        return 500
def calcular_irrf(salario_base):
    if salario_base <= 2500:
        return 0
    elif salario_base <= 5000:
        return (salario_base - 2500) * 0.15
    else:
        return (salario_base - 2500) * 0.275
total_liquido = 0
total_impostos = 0
maior_liquido = 0
while True:
    salario_bruto = float(input("Digite o salário bruto (0 para encerrar): R$ "))
    if salario_bruto == 0:
        break
    inss = calcular_inss(salario_bruto)
    salario_base = salario_bruto - inss
    irrf = calcular_irrf(salario_base)
    salario_liquido = salario_bruto - inss - irrf
    impostos = inss + irrf
    print(f"Salário líquido: R$ {salario_liquido:.2f}")
    total_liquido = total_liquido + salario_liquido
    total_impostos = total_impostos + impostos
    if salario_liquido > maior_liquido:
        maior_liquido = salario_liquido
print("\n===== RESUMO DA FOLHA DE PAGAMENTO =====")
print(f"Total de salários líquidos: R$ {total_liquido:.2f}")
print(f"Total de impostos: R$ {total_impostos:.2f}")
print(f"Maior salário líquido: R$ {maior_liquido:.2f}")

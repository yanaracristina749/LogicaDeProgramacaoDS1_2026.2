ana = 0
joão = 0
maria = 0  
while True:
    voto = int(input("Digite seu voto (1-Ana, 2-João, 3-Maria, 0-Encerrar):"))
    if voto == 0:
        break
    elif voto == 1:
        ana = ana + 1
    elif voto == 2:
        joão = joão + 1
    elif voto == 3:
        maria = maria + 1
    else:
        print("Voto Inválido! Digite novamente:")
print("Votos da Ana:", ana)
print("Votos da João:", joão)
print("Votos da Maria:", maria)
if ana > joão and ana > maria:
    print("A vencedora é Ana!")
elif joão > ana and joão > maria:
    print("O vencedor é João!")
elif maria > ana and maria > joão:
    print("A vencedora é Maria!")
else:
    print("Houve um empate!")
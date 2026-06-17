import random
secret=random.randint(1,100)

print("---------------------------------")
print("Bem-vindo ao jogo da advinhação!")
print("---------------------------------")
print("Escolha um número entre 1 e 100 e tente advinhar o número escolhido pelo computador.")

for i in range(1,101):
    num=int(input("Digite um número: "))
    if num==secret:
        print("--------------------------------------------------")
        print("Parabéns! Você acertou o número!")
        print(f"Você acertou o número secreto em {i} tentativas!")
        print("Fim do jogo!")
        print("--------------------------------------------------")
        break
    elif num>100:
        print("O número digitado é maior que o permitido.")
        print("Tente novamente!")
        continue
    elif num<1:
        print("O número digitado é menor que o permitido.")
        print("Tente novamente!")
        continue
    else:
        if num>secret:
            print("--------------------------------------------------")
            print("Tente novamente!")
            print("Dica: O número secreto é MENOR que o seu chute.")
            print(f"essa foi sua tentativa número {i}/100")
            print("--------------------------------------------------")
                
        else:
            print("--------------------------------------------------")
            print("Tente novamente!")
            print("Dica: O número secreto é MAIOR que o seu chute.")
            print(f"essa foi sua tentativa número {i}/100")
            print("--------------------------------------------------")
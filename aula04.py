import random

numero_pc = random.randint(0,5)
n = int(input("Tentar adivinhar que numero (0-5) que pensei:"))
if n == numero_pc:
    print('Parabéns,vc acertou')
else:
    print(f"Você errou, pensei no numero {numero_pc")
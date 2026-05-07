#1. Criar e coletar um vetor [50] inteiro. Calcular e exibir:
#a. A média dos valores entre 10 e 200;
#b. A soma dos números ímpares.

vetor: int = [0]*50
soma: int = 0
media: int = 0
soma_impar: int = 0
n: int = 0

for cont in range (0, 50, 1):

   vetor [cont] = int(input("Insira valor um inteiro: "))

   if (vetor [cont] >= 10) and (vetor [cont] <= 200):
      soma += vetor [cont]
      n += 1

   if ((vetor [cont] % 2) != 0):
      soma_impar += vetor [cont]

if (n > 0):
   media = soma / n

print("Média dos valores entre 10 e 200: ", media)

print("Soma dos números ímpares: ", soma_impar)
#4. Criar e coletar em um vetor [30] real e calcular e exibir:
#a. A média do grupo;
#b. A quantidade de notas acima do grupo;
#c. As posições dos valores abaixo da média do grupo.

vetor: float = [0]*30
media: float = 0
acima: int = 0
abaixo: int = 0
n: int = 0

for cont in range (0, 30, 1):
   vetor [cont] = int(input("Insira uma nova nota: "))
   media += vetor [cont]
   n += 1

media = media / n

for cont in range (0, 30, 1):
   if (vetor [cont] < media) :
      abaixo += 1

   if (vetor [cont] > media) :
      acima += 1

print("Média do grupo: ", media)
print("Quantidade de notas acima da media: ", acima)
print("Quantidade de notas abaixo da media: ", abaixo)
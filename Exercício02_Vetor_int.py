#2. Criar e coletar um vetor [100] inteiro e exibir:
#a. O maior e o menor valor;
#b. A média dos valores.

vetor: int = [0]*10
maior: int = 0
menor: int = 0
media: int = 0

for cont in range (0, 10, 1):
   vetor [cont] = int(input("Insira um numero inteiro: "))

   if (cont == 0) :
      maior = vetor [0]
      menor = vetor [0]

   if (vetor [cont] > maior) :
      maior = vetor [cont]

   if (vetor [cont] < menor) :
      menor = vetor [cont]

   media += vetor [cont]

media = media/100

print("Maior valor: ", maior)
print("Menor valor: ", menor)
print("Média: ", media)
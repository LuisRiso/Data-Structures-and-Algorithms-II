#Algoritmo de Ornacao Linear

#Radix-Sort - O(n)

#Entrada eh restrita pois possuem entrada de elementos com digitos fixo ou quantidade de letras fixas

#Ordena-se pelo digito menos significativo para o mais significativo (idem a uma string)
#A ordenacao precisa ser estavel para poder conseguir ordenar

#Recebe uma lista e por qual digito deve ordenar
#1 eh o digito menos significativo
def CountingSortDigito(lista, casaDigitos):
    B = [None for _ in range(0, len(lista))]
    C = [0 for _ in range(0, 10)] #vai de 0 ate 9
    for a in lista:
        indice = (a // (10**casaDigitos) % 10)
        C[indice] += 1
    for i in range(1, 10):
        C[i] = C[i] + C[i-1]
    for i in range(len(lista)-1, -1, -1): #vai puxar de tras para frente e tornar o algoritmo estavel
        a = lista[i]
        indice = (a // (10**casaDigitos) % 10)
        B[C[indice] - 1] = a
        C[indice] -= 1    
    return B

def RadixSort(lista, casaDigitos):
    for d in range(0, casaDigitos): #1 eh o digito menos significativo, 2 eh o segundo digito menos significativo
        lista = CountingSortDigito(lista, d)
    return lista

A = [315, 312, 214, 235, 181]
print(RadixSort(A, 3))


#Bucket-Sort - O(n)
#A entrada sao valores fracionados
#Estao limitados de [0, 1) | valores de ponto flutuate de 0 ate 1
#Devem ser uniformemente distribuidos | os valores estao bem espelhados sem grandes concentracoes de dados

#bucket = balde
#Divide em baldes menores
#Depois ordena essas baldes com o insertion-sort
#Depois junta todos os baldes

def insertion_sort(lista):
  for i in range(1, len(lista)):
    j = i
    valor = lista[j]
    while j > 0 and lista[j-1] > valor:
      #lista[j-1] precisa ir pra direita
      lista[j] = lista[j-1]
      j = j - 1
    lista[j] = valor
  return lista

def BucketSort(lista):
    n = len(lista)
    buckets = [[] for _ in range(n)] #o tradicional eh que cada bucket eh uma lista ligada, mas usaremos uma lista normal
    for a in lista:
        indice = int(a * n) #pego apenas a parte inteira do valor
        buckets[indice].append(a)
    for b in buckets:
        insertion_sort(b)
    #for b in buckets:
    #    print(b)
    
    indice = 0
    for balde in buckets:
        for a in balde:
            lista[indice] = a
            indice += 1


import random
random.seed(42)
lista = [random.random() for _ in range(5)]
print(lista)
BucketSort(lista)
print(lista)

#import matplotlib.pyplot as plt
#plt.hist(A, bins=100, edgecolor='black')
#plt.show()
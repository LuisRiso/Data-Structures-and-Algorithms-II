import sys
import random

#Algoritmos de Ordenacao -- Mais otimizados

#Paradigma de Divisao e Conquista | eh um paradigma de disign de algoritmos
#Possui tres fazes
# 1a - divisao
# 2a - conquista
# 3a - combinacao

#Fase da Divisao

#Divide o problema em subproblemas menores
#Tendo solucao dos problemas menores eh necessario combinar a solucao para o problema maior

#Mesma ideia da recursao
#Quebra em um problema menor e usa o resultado para resolver um problema maior

#Fase da Conquista
#Fase que os problemas estao/foram resolvidos

#Fase da Combinacao
#Ira combinar os subproblemas menores a fim de alocalos em uma unica lista

#Algoritmo | Merge-sort
#Explicando o merge-sort
#intercalacao ou merge trata-se da lista combinada das sublistas

#Ex numeros originais:     13 ; 07 ; 42 ; 33 ; 70 ; 02 ; 18 ; 90
#Divide em duas sublistas: 13 ; 07 ; 42 ; 33 | 70 ; 02 ; 18 ; 90
#Ordena as duas sublistas: 07 ; 13 ; 33 ; 42 | 02 ; 18 ; 70 ; 90
#Faz as juncao das duas sublistas em uma lista unica atraves de duas flags de ordenacao
#Sublistas: 07 ; 13 ; 33 ; 42 | 02 ; 18 ; 70 ; 90
#           i                   j
#Compara o valor de i e j e vai alocando os valores menores e caminhando i ou j
#Aloca o valor menor na lista final: 02 ; ...
#Sublistas: 07 ; 13 ; 33 ; 42 | 02 ; 18 ; 70 ; 90
#           i                        j+1
#Compara e aloca o valor menor na lista final: 02 ; 07
#Sublistas: 07 ; 13 ; 33 ; 42 | 02 ; 18 ; 70 ; 90
#                i+1                 j+1
#...
#Repete-se ate a lista final ser formada: 02 ; 07 ; 13 ; 18 ; 33 ; 42 ; 70 ; 90

#Esse algoritmo faz somente a fase da intercalacao

#Fase da combinacao | merge sozinho
#Complexidade sozinho O(n) -> soma das primeiras listas | passa somente uma vez

#Fase da Divisao eh trivial | mergesort sozinho
#Complexidade sozinho O(1) sem considerar as recursoes em sequencia

#Complexidade integrada a recursao do mergesort | mergesort + merge
#Analisado por meio da Arvore de recursao --> tenta entender o tamanho dos problemas quando chama a recursao
#Ha log (n) na base 2 por niveis niveis para fazer as intercalacoes
#Dessa forma, a complexidade eh O(n log[n])
#O(n log[n]) eh o melhor algoritmo de ordenacao possivel
#Problema: usa o dobro da memoria --> se a lista for muuuuuuuuuuuito grande pode ser um problema

def merge(listaA, listaB):
    lista = []
    i = 0
    j = 0
    while i < len(listaA) and j < len(listaB):
        if listaA[i] < listaB[j]:
            lista.append(listaA[i])
            i += 1
        else:
            lista.append(listaB[j])
            j += 1
    while i < len(listaA):
        lista.append(listaA[i])
        i += 1
    while j < len(listaB):
        lista.append(listaB[j])
        j += 1
    print(f"A lista {lista}")
    return lista

def mergesort(lista):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2 #o // = divisao inteira --> divide e pega a parte inteira
    print(f"Meio = {meio} e Lista = {lista}")
    listaA = mergesort(lista[:meio]) #ordena a primeira metade
    listaB = mergesort(lista[meio:]) #ordena a segunda metade
    print(f"Lista A: {listaA}")
    print(f"Lista B: {listaB}")
    return merge(listaA, listaB)


#listaA = [1, 18, 33, 42]
#listaB = [2, 13, 16, 46]
#lista = merge(listaA, listaB)
#print(lista)

#lista = [18, 1, 33, 42, 16, 46, 2, 13]
#lista = mergesort(lista)
#print(f"Mista Merge-sort = {lista}")

#Algoritmo | Quick-sort | tambem eh divisao e conquista, mas vai agir diferente do merge
#A fase da divisao: vai escolher um elemento da lista para ser o pivot
#A primeira parte da lista sao os elementos menores que o pivot
#A segunda parte sao os elementos maiores que o pivot

#Usando apenas uma lista divide em tres partes
#Menor que o pivot (i ate j)
#Maior que o pivot (j+1 ate k)
#Elementos que nao revisao (k+1)

#Pior caso: recebe uma lista completamente ordenada
#Melhor caso: quando particionada a lista proximo a metade
#Complexidade pior caso: O(n²)
#Complexidade melhor caso: O(n.log(n))

#A probabilidade de dois elementos serem comparados eh equivalente a distancia deles
#Probabilidade de i e j serem comparados = 2 / j - i + 1
#Numero de comparacoes que o quicksort faz = 2.n.ln n = Complexidade media: O(n.log(n))

#Vantagem quicksort: nao usa memoria extra

#lista = [18, 1, 33, 42, 16, 46, 2, 13]
def partition(lista, esq, dir):
    r = random.randint(esq, dir)
    print(f"r = {r}")
    aux = lista[r]
    print(f"aux = {aux}")
    lista[r] = lista[esq]
    print(f"lista[r] = {lista[r]}")
    lista[esq] = aux
    print(f"lista[esq] = {lista[esq]}")
    print(f"para r = {r} a lista = {lista} apos troca")
    j = esq
    pivot = lista[esq]
    for k in range(esq+1, dir+1, 1):
        #print(f"lista[k] = {lista[k]}")
        if lista[k] < pivot:
            #print("entrou no if")
            j += 1
            aux = lista[k]
            print(f"|| aux = {aux}")
            lista[k] = lista[j]
            print(f"|| lista[k] = {lista[k]}")
            lista[j] = aux
            print(f"|| lista[j] = {lista[j]}")
        print(f"lista ordenando = {lista}")
        #print(f"k = {k}")
    lista[esq] = lista[j]
    lista[j] = pivot
    print(f"lista ordenada {lista} pelo pivot sendo {pivot}")
    print(f"meu j = {j}")
    return j

def quicksort(lista, esq, dir): #recebe os indices de onde comeca a lista e onde termina a lista | indices inclusive
    if esq < dir:
        p = partition(lista, esq, dir) #descobre a posicao que o p (pivot) estah
        #print(f"meu p = {p}")
        quicksort(lista, esq, p-1) #puxa a lista da esquerda e o proprio pivot ja estah certo
        quicksort(lista, p+1, dir) #puxa a lista da direita

lista = [18, 1, 33, 42, 16, 46, 2, 13]
quicksort(lista, 0, len(lista)-1)
print(lista)

#sys.setrecursionlimit(100000)
#lista_ordenada = list(range(0, 100000, 1))
#quicksort(lista_ordenada, 0, len(lista)-1)
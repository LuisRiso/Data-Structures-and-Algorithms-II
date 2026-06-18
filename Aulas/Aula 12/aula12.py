#Ordenacao Linear O(n)
#Nao eh beseado em comparacoes

#Entrada: inteiros de 0 ate K

#Vai conseguir um algoritmo de O(n + k)
#Se K for O(n)
#Entao o algoritmo eh O(n) [fica linear]

#Counting-Sort

#Vai receber uma lista de valores e vai contar quantos elementos sao maiores ou menores que determinado valor

#eh um algoritmo instaval
#nao respeita a ordem de alocacao na lista caso seja um valor repetido
#se esse valor vier com outros valores, havera uma troca de ordem nessa lista
def CountingSort(lista, k):
    B = [None for _ in range(0, len(lista))]
    C = [0 for _ in range(0, k+1)]

    for a in lista: 
        C[a] += 1

    for i in range(1, k+1):
        C[i] = C[i] + C[i-1]

    for a in lista:
        B[C[a] - 1] = a
        C[a] -= 1 #vai decrementar a quantidade em C e garantir que se ouver repeticao seja alocado em B
    
    return B

#D = [3, 3, 4, 2, 1, 1, 8, 0]
#print(CountingSort(D, 8))

#Ordenacao Estavel (Stable)
#Mantem a ordem relativa de elementos iguais
#frequentemente, procuramos algoritmos estaveis
#devem respeitar a ordem em que os valores aparecem primeiro

def StableCountingSort(lista, k):
    B = [None for _ in range(0, len(lista))]
    C = [0 for _ in range(0, k+1)]

    for a in lista: 
        C[a] += 1
    print(f"C depois do primeiro for {C}")

    for i in range(1, k+1):
        C[i] = C[i] + C[i-1]
        print(f"C dentro do segundo for {C}")
    print(f"C depois do segundo for {C}")

    for i in range(len(lista)-1, -1, -1): #vai puxar de tras para frente e tornar o algoritmo estavel
        a = lista[i]
        B[C[a] - 1] = a
        print(f"B dentro do terceiro for {B}")
        C[a] -= 1 
        print(f"C dentro do terceiro for {C}")
    
    return B

E = [3, 3, 4, 2, 1, 1, 8, 0]
print(StableCountingSort(E, 8))
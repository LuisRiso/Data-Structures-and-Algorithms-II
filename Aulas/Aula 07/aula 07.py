#Algoritmos de Ordenação

#Invariante de laco: afirmacao que ela eh sempre verdadeira
#Prova que comeca verdadeira
#Prova que a cada interacao mantem-se verdadeira
#Ao final sendo sempre verdadeira: te fornece uma propriedade interessante

#Bubble-sort
#Na iteracao i, os ultimos i elementos sao os maiores e estao ordenados
#Algoritmo vai comparando os elemetos dois a dois
#Se os elementos comparados estiverem na ordem errada, troca-se eles

#Sempre que pegar o maior valor, vai coloca-lo no final e nao vai precisar mexer mais nele
#A cada iteracao, o maior elementos restante vai sendo alocado no final

#Complexidade: O(n²) --> eh uma PA
def bubble_sort(lista):
    k = len(lista) - 1 #inteiro que serah a ultima posicao da lista 
                       #posicao que ira acertar o elemento da lista
    
    for i in range(k, 0, -1): #i vai de tras para frente, vai do k ate o 0 pulando de 1 em 1
        verifica_troca = False #verificador da iteracao para observar se a lista esta ordenada --> otimizacao do codigo
        #print(f"i = {i}")
        for j in range(0, i, 1):
            #print(f"j = {j}")
            if lista[j] > lista[j+1]: #verifica se os elementos estao investidos
                aux = lista[j]
                lista[j] = lista[j+1]
                lista[j+1] = aux
                verifica_troca = True #caso haja uma troca, significa que a lista nao esta ordenada ainda
        #caso nao haja nenhuma troca na iteracao, significa que a lista esta totalmente ordenade
        if verifica_troca == False:
            return

lista = [5, 99, 13, 18, 1, 30]
print("lista nao ordenada bubble_sort")
print(lista)
bubble_sort(lista) #lista eh passada como referencia, nao eh necessario um return
print("lista ordenada bubble_sort")
print(lista)
print("\n")


#Inserction-sort
#Vai deixar um pedaco do vetor ordenado
#Vai deixar o primeiro ordenado
#Depois vai aumentar o numero de elementos ordenados
#Na segunda iteracao, serao dois elementos ordenados
#A cada iteracao, irah deixar os i elementos ordenados
#Na i-ehzima iteracao, irah deixar os n elementos ordenados
#O novo elemento inserido, irah puxar o novo elementos para a posicao correta dele
#Na i-ezima iteracao, os i primeiro termos, sao os termos originais e estao ordenados

#Complexidade: O(n²) --> eh uma PA
#Algoritmo bom para lista mais ou menos ordenadas
#Particurlamente bom para vetores pequenos
def insertion_sort(lista):
    for i in range(1, len(lista)): 
        j = i #elementos que estah entrando na lista ordenada
        valor = lista[j] #vai guardar o elementos e passar os demais para frente
        while j > 0 and lista[j-1] > valor: #enquanto j nao for o primeiro elemento da lista
            #lista[j-1] precisa ir para direita
            lista[j] = lista[j-1]
            j = j - 1
            #print(f"Lista do j[{j}] = {lista}")
        lista[j] = valor
        #print(f"Lista do i[{i}] = {lista}")

lista = [5, 99, 13, 18, 1, 30]
print("lista nao ordenada insertion_sort")
print(lista)
insertion_sort(lista)
print("lista ordenada insertion_sort")
print(lista)
print("\n")

#Selection-sort
#seleciona o menor valor e aloca na posicao certa
#ordena os i primeiros valores da lista
#aloca o primeiro valor como o menor valor e insere o elemento anterior na posicao do menor valor
#da sequencia fazendo isso em toda a lista
#como o i valor eh garantido o menor valor, soh eh preciso olhar a lista para frente
#
#na i-ezima interacao os i primeiros elementos sao os menores e estao ordenados

#Complexidade: O(n²) --> eh uma PA
#"menos eficiente", pois nao vai ordenado um pouco mais a lista ao longo das iteracoes
#em compensacao, o selection-sort faz menos trocas, podendo ser melhor para o HD em comparacao ao bubble-sort
def selection_sort(lista):
    for i in range(len(lista)): #vai passar do 1º elemento (posicao 0) e subindo ate o ultimo elemento de 1 em 1
        #quero colocar o menor elemento de lista[i:-1] (menor elemento) na posicao i
        indice_menor = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[indice_menor]:
                indice_menor = j
        aux = lista[i]
        lista[i] = lista[indice_menor]
        lista[indice_menor] = aux

lista = [5, 99, 13, 18, 1, 30]
print("lista nao ordenada selection-sort")
print(lista)
selection_sort(lista)
print("lista ordenada selection-sort")
print(lista)

#Todos os 3 algoritmos sao O(n²) --> possuem um alto consumo e gastam muito tempo
#No geral sao ruins por conta disso
#Se voce quer ordenar, nao escolha nenhum dos tres
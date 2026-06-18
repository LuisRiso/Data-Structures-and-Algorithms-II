
#Algoritmo de ordenacao usando heap

#Vai usar um heap para um algoritmo de ordenacao
#Vai pegar o valor maximo da primeira posicao
#Irah inserir esse maior valor na ultima posicao da lista heap que ficou vaga

#Fila de prioridade: conjunto de elementos
#Cria operacoes: aloca e retira elementos com maior prioridade
#Utiliza o "Heap" para fazer essas operacoes
#Caracteristicas Max Heap:
# -> Pai eh maior que os filhos 
# -> Arvore binaria quase completa
# --->> Em todos os niveis, exeto os ultimos, os nohs estao completos
# O maior valor estarah na raiz dessa forma

#Momentaneamente uma das regras do heap serah desconsiderada para ordenar o max
#No caso a regra que serah quebra eh: Pai eh maior que os filhos

#A arvore serah tipacamente implementada como um vetor por seguir a regra de ser quase completa

#Para um noh, havera um calculo para inserir os filhos na arvora do vetor
#O filho esquerdo serah: 2*i + 1
#O filho direito seah: 2*i + 2

#Para encontrar o pai: piso de (i-1/2) ou i-1//2 (divisao inteira --> fornece somente a parte inteira da divisao)

#Complexidade do algoritmo: O(n.log(n))
#O heap-sort entra junto com merge-sort e quick-sort nos n.log(n) 
#Vantagem: eh in-place (nao utiliza memoria auxiliar)
#Vantagem: eh garantidamente n.log(n)
#Desvantagem: as constantes deles sao maiores

class MaxHeap:
    def __init__(self, lista):
        self.dados = lista #recebe a lista que serah convertida para heap
        self.tamanho = len(lista)
        self.construtor_heap() #transforma uma lista que nao eh um heap em um heap

    def construtor_heap(self):
        #Verifica a posicao de baixo para cima fazendo a ordenacao do heap para transforma-la em um heap
        #self.tamanho // 2 - 1 : as folhas jah sao heap, começa a partir do (ultimo noh interno)
        for i in range(self.tamanho // 2 - 1, -1, -1): #Vai ateh -1 para poder pegar todos os elementos ateh a posicao 0
            self.desce_heap(i)

    def heap_sort(self):
        for i in range(self.tamanho-1, 0, -1):
            print(f"Dados antes: {self.dados}")
            self.dados[0], self.dados[i] = self.dados[i], self.dados[0]
            self.tamanho -= 1
            print(f"Dados depois: {self.dados}")
            self.desce_heap(0)
            print(f"Dados desce-heap: {self.dados}")

    #Vai quebrar momentaneamente a regra: Pai eh maior que os filhos
    def sobe_heap(self, i):
        if i == 0:
            return
        pai = (i-1)//2
        if self.dados[i] > self.dados[pai]:
            self.dados[i], self.dados[pai] = self.dados[pai], self.dados[i] #faz a inversao sem usar auxiliar por uma tupla
            self.sobe_heap(pai)

    #Vai inserir sempre o mais a esquerda possivel da arvore
    def inserir(self, valor):
        self.dados.append(valor)
        self.tamanho += 1
        self.sobe_heap(self.tamanho - 1)

    def desce_heap(self, i):
        esq = (2*i) + 1 #calculo posicao filho esquerdo
        dir = (2*i) + 2 #calculo posicao filho direito
        maior = -1 
        if esq <= self.tamanho-1: #verifica se esq estah dentro do alcance dos indices existentes
            maior = esq #aloca o indice esquerdo no maior
        if dir <= self.tamanho-1 and self.dados[dir] > self.dados[esq]:
            maior = dir #aloca o indice direito no maior
        if maior != -1 and self.dados[maior] > self.dados[i]:
            self.dados[i], self.dados[maior] = self.dados[maior], self.dados[i]
            self.desce_heap(maior) #passa o indice para onde o menor foi para comparar os dados abaixo dele


    #Vai puxar o mais a direita possivel para a raiz da arvore
    def remover(self):
        if self.tamanho == 0:
            return None
        maximo = self.dados[0]
        self.dados[0] = self.dados[self.tamanho-1] #puxa sempre o ultimo elemento para a primeira posicao
        self.dados.pop() #pop vai remover o ultimo elemento da lista e retornar o valor
        self.tamanho -= 1
        if self.tamanho > 0:
            self.desce_heap(0)
        return maximo
    

L = [18, 1, 6, 33, 42, 31]
H = MaxHeap(L)
print(H.dados)
H.heap_sort()
print(H.dados)

def SelectionSort(lista):
    for i in range(len(lista)-1, 0, -1):
        maior = 0
        for j in range(1, i+1):
            if lista[j] > lista[maior]:
                maior = j
            aux = lista[i]
            lista[i] = lista[maior]
            lista[maior] = aux

#lista = [18, 1, 6, 33, 42, 31]
#SelectionSort(lista)
#print(lista)


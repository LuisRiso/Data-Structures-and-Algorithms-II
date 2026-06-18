
#Arvore AVL (Adelson, Vesky e Landis)

#Eh uma arvore binaria de busca
#Segue a mesma logica de uma arvore binaria
#Se começar a colar os elementos ordenados ou ordenados ao contraria vai virar uma lista ligada

#Como resolve o problema: Vai calcular a diferenca entra a altura da sub-arvore esquerda e sub-arvore direita
#Fator de balanceamento: altura sub-arvore esquerda menos altura sub-arvore direita
#Fator de balanceamento [FB] = Hesq - Hdir
#Fator de balanceamento de qualquer noh pertencia a {-1, 0, 1} ==> obrigatoriamente tem que estar dentro desses valores
#Usa tambem de rotacoes para consertar o balanceamento da arvore

#Uma arvore vazia tem altura (-1)
#Um noh sozinho (sem filhos) tem altura zero

class Node:
    def __init__(self, dado):
        self.dado = dado
        self.esq = None
        self.dir = None
        self.altura = 0

def altura(noh_y):
    if noh_y == None:
        return -1
    return noh_y.altura
   
def rotacaoDireita(noh_y):
    noh_x = noh_y.esq
    noh_y.esq = noh_x.dir
    noh_x.dir = noh_y
    
    noh_y.altura = max(altura(noh_y.esq), altura(noh_y.dir)) + 1 #o noh y precisa ser calculado primeiro para poder atualizar os valores da altura
    noh_x.altura = max(altura(noh_x.esq), altura(noh_x.dir)) + 1 #o noh x serah calculado depois com os valores atualizados do noh
    
    return noh_x
    
def rotacaoEsquerda(noh_y):
    noh_x = noh_y.dir
    noh_y.dir = noh_x.esq
    noh_x.esq = noh_y
    
    noh_y.altura = max(altura(noh_y.esq), altura(noh_y.dir)) + 1 #o noh y precisa ser calculado primeiro para poder atualizar os valores da altura
    noh_x.altura = max(altura(noh_x.esqa), altura(noh_x.dir)) + 1 #o noh x serah calculado depois com os valores atualizados do noh
    
    return noh_x

#FB = Fator de Balanceamento
def FB(noh_y):
    return altura(noh_y.esq) - altura(noh_y.dir)

def insere(noh_y, dado):
    if noh_y == None:
        return Node(dado)
    
    if dado < noh_y.dado:
        noh_y.esq = insere(noh_y.esq, dado)
        #verifica se desbalanceou para esquerda
        if FB(noh_y) == 2:
            if dado > noh_y.esq.dado:
                #inseriu na direita da esquerda
                noh_y.esq = rotacaoEsquerda(noh_y.esq)
            noh_y = rotacaoDireita(noh_y)
            
    elif dado > noh_y.dado:
        noh_y.dir = insere(noh_y.dir, dado)
        if FB(noh_y) == -2:
            #verificar se inseriu na esquerda da direita
            if dado < noh_y.dir.dado:
                noh_y.dir = rotacaoDireita(noh_y.dir)
            noh_y = rotacaoEsquerda(noh_y)
        
    else:
        print("dado igual") #depende da aplicacao | cada aplicacao precisa tratar esse caso a sua maneira
        return noh_y
    
    #corrigindo a altura apos a insercao
    noh_y.altura = max(altura(noh_y.esq), altura(noh_y.dir)) + 1
    return noh_y


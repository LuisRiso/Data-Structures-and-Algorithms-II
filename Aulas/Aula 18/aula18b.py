import random
import sys

# Classe que representa um nó da árvore AVL
class node:
    def __init__(self, dado):
        self.dado = dado
        self.esq = None
        self.dir = None
        self.altura = 0

# Função para retornar a altura de um nó
def altura(y):
    if y is None:
        return -1
    return y.altura

# Rotação simples à direita (caso LL)
def rotacaoDireita(y):
    x = y.esq
    y.esq = x.dir
    x.dir = y

    y.altura = max(altura(y.esq), altura(y.dir)) + 1
    x.altura = max(altura(x.esq), altura(x.dir)) + 1

    return x

# Rotação simples à esquerda (caso RR)
def rotacaoEsquerda(y):
    x = y.dir
    y.dir = x.esq
    x.esq = y

    y.altura = max(altura(y.esq), altura(y.dir)) + 1
    x.altura = max(altura(x.esq), altura(x.dir)) + 1

    return x

# Fator de balanceamento
def fb(y):
    return altura(y.esq) - altura(y.dir)

# Inserção balanceada (AVL)
def insere(y, dado):
    if y is None:
        return node(dado)

    if dado < y.dado:
        y.esq = insere(y.esq, dado)
        # Verificar desbalanceamento à esquerda
        if fb(y) == 2:
            if dado > y.esq.dado:
                # Inserção na direita da subárvore esquerda (caso LR)
                y.esq = rotacaoEsquerda(y.esq)
            y = rotacaoDireita(y)

    elif dado > y.dado:
        y.dir = insere(y.dir, dado)
        # Verificar desbalanceamento à direita
        if fb(y) == -2:
            if dado < y.dir.dado:
                # Inserção na esquerda da subárvore direita (caso RL)
                y.dir = rotacaoDireita(y.dir)
            y = rotacaoEsquerda(y)

    else:
        # Valor duplicado — ignorar ou tratar conforme necessidade
        # print("Valor duplicado: ", dado)
        return y

    # Atualizar altura
    #corrigir a altura de y
    y.altura = max(altura(y.dir), altura(y.esq)) + 1
    return y

# Busca binária
def busca(T, dado):
    if T is None:
        return None
    if dado < T.dado:
        return busca(T.esq, dado)
    elif dado > T.dado:
        return busca(T.dir, dado)
    else:
        return T

#aumenta a capacidade do cidade para nao estourar a pilha
sys.setrecursionlimit(1000000)

# Execução principal
T = None
#operacoes = int(input("Número de operações: "))
operacoes = int(sys.argv[1]) 
#vai entrar com o numero de operacao 
#as operacao consistem em  inserir todos os elementos de 0 ateh a quantidade de operacoes e depois buscar os elementos

# Inserção de valores sequenciais na árvore AVL
for i in range(operacoes):
    T = insere(T, i)

# Busca por cada valor inserido
for i in range(operacoes):
    resultado = busca(T, i)
    # Aqui você pode usar print(resultado.dado) para confirmar a busca

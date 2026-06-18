import matplotlib
matplotlib.use('TkAgg')  # ou 'Agg' se você não precisa exibir janelas, apenas salvar imagens
import matplotlib.pyplot as plt

# Função para desenhar a árvore binária usando matplotlib
def desenhar_arvore(raiz):
    fig, ax = plt.subplots(figsize=(16, 12))
    ax.axis('off')

    def _desenhar(raiz, x, y, dx):
        if raiz is None:
            return
        ax.text(
            x, y, str(raiz.dado),
            ha='center', va='center',
            fontsize=16,
            bbox=dict(
                boxstyle="circle,pad=0.6",
                facecolor='lightblue',
                edgecolor='black',
                linewidth=1.5
            )
        )

        if raiz.esq:
            nx, ny = x - dx, y - 1.5
            ax.plot([x, nx], [y, ny], 'k-', linewidth=1.5)
            _desenhar(raiz.esq, nx, ny, dx / 2)

        if raiz.dir:
            nx, ny = x + dx, y - 1.5
            ax.plot([x, nx], [y, ny], 'k-', linewidth=1.5)
            _desenhar(raiz.dir, nx, ny, dx / 2)

    _desenhar(raiz, x=0, y=0, dx=8)
    plt.show()

# Classe do nó da árvore
class node:
    def __init__(self, dado):
        self.dado = dado
        self.esq = None
        self.dir = None
        self.altura = 0

# Função para obter a altura de um nó
def altura(y):
    if y is None:
        return -1
    return y.altura

# Rotações AVL
def rotacaoDireita(y):
    x = y.esq
    y.esq = x.dir
    x.dir = y

    y.altura = max(altura(y.esq), altura(y.dir)) + 1
    x.altura = max(altura(x.esq), altura(x.dir)) + 1

    return x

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

# Inserção AVL
def insere(y, dado):
    if y is None:
        return node(dado)

    if dado < y.dado:
        y.esq = insere(y.esq, dado)
        if fb(y) == 2:
            if dado > y.esq.dado:
                y.esq = rotacaoEsquerda(y.esq)
            y = rotacaoDireita(y)

    elif dado > y.dado:
        y.dir = insere(y.dir, dado)
        if fb(y) == -2:
            if dado < y.dir.dado:
                y.dir = rotacaoDireita(y.dir)
            y = rotacaoEsquerda(y)

    else:
        print("dado igual")
        return y

    y.altura = max(altura(y.dir), altura(y.esq)) + 1
    return y

# Busca em árvore binária
def busca(T, dado):
    if T is None:
        return None
    if dado < T.dado:
        return busca(T.esq, dado)
    elif dado > T.dado:
        return busca(T.dir, dado)
    else:
        return T

# Execução principal
T = None
valor = input()

while valor != '':
    T = insere(T, int(valor))
    desenhar_arvore(T)
    valor = input()

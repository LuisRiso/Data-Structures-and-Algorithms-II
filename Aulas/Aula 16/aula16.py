#Arvore de Busca
#Rotacao de arvores

class noh:
    def __init__(self, dado):
        self.dado = dado
        self.filhoEsq = None
        self.filhoDir = None

def rotacionaEsquerda(raiz):
    novaRaiz = raiz.filhoDir #vai passar o valor direito mais acima da arvore como uma nova raiz
    raiz.filhoDir = novaRaiz.filhoEsq #passa o valor esquerdo que estava abaixo do antigo valor direito como novo valor direito
    novaRaiz.filhoEsq = raiz #puxa o restante da arvore toda para cima
    return novaRaiz

def rotacionaDireita(raiz):
    novaRaiz = raiz.filhoEsq #vai passar o valor esquerdo mais acima da arvore como uma nova raiz
    raiz.filhoEsq = novaRaiz.filhoDir #passa o valor direito que estava abaixo do antigo valor esquerdo como novo valor esquerdo
    novaRaiz.filhoDir = raiz #puxa o restante da arvore toda para cima
    return novaRaiz

def imprime(A):
    if A == None:
        return
    print("(", end = '')
    imprime(A.filhoEsq)
    print(" , ", end = '')
    print(A.dado, end = '')
    imprime(A.filhoDir)
    print(")", end = '')

A = noh(5)
A.filhoDir = noh(7)
imprime(A)
print("")

A = rotacionaEsquerda(A)
imprime(A)
print("")

A = rotacionaDireita(A)
imprime(A)
print("")


#Arvore de Busca

#Para busca é particularmente interessante
#Operação de inserção, remoção e busca são O(h) (h = tamanho da arvore)

#Problema:
#Dependendo da forma como os dados são inseridos a arvore pode não ficar balanceada
#Isso diminui a eficiencia porque o tempo O(h) passa a ser O(n)

#Um dos modos de resolver o problema: Tecnica de rotacao
#Rotaciona a arvore para esquerda ou direita a arvore para ser suficientemente balanceada (altura próxima de log(n))
#Pode ser usado para balancear uma arvore

#Arvore Rubro-Negra Esquerdista (mais facil de entender e implementar do que a Tradicional)
#Utilizado para definir as rotações de uma arvore binaria
#Impoe algumas regras na arvore para saber quando e como rotacionar para ter uma arvore balanceada
#Arvore Rubro-Negra Esquerdista 
#Pode aparecer com explicacoes de nohs vermelhos e negros ou arestas

#Todo noh tem dois filhos
#Menores estão a esquerda | Maiores estao a direita
#Propriedades adicionais 
#   1) Todo noh eh negro ou vermelho
#   2) O noh vermelho eh filho esquerdo do pai. A raiz eh negra
#   3) Todo noh vermelho tem filhos negros
#   4) As arvores vazias são folhas e sao negras (nao tem nenhum noh e sao Nones tambem)
#   5) Para qualquer noh X da arvore, a distancia do noh para qualquer folha descendente dele 
#      passa pelo mesmo numero de nohs negros (Altura negra x) [Nao quer quebrar em hipotese alguma]

#Ramo mais cumprido: tera uma sequencia de nohs sendo um vermelhor e um negro em sequencia ate chegar a folha negra
#Ramo mais curto: terah somente nohs negros

class noh:
    def __init__(self, dado):
        self.dado = dado
        self.filhoEsq = None
        self.filhoDir = None
        self.cor = True #Booleano True (Vermelho) | False (Preto)

def rotacionaEsquerda(raiz):
    novaRaiz = raiz.filhoDir #vai passar o valor direito mais acima da arvore como uma nova raiz
    raiz.filhoDir = novaRaiz.filhoEsq #passa o valor esquerdo que estava abaixo do antigo valor direito como novo valor direito
    novaRaiz.filhoEsq = raiz #puxa o restante da arvore toda para cima
    novaRaiz.cor = raiz.cor #herda a cor da raiz antiga
    raiz.cor = True #a raiz antiga sempre serah vermelho
    return novaRaiz

def rotacionaDireita(raiz):
    novaRaiz = raiz.filhoEsq #vai passar o valor esquerdo mais acima da arvore como uma nova raiz
    raiz.filhoEsq = novaRaiz.filhoDir #passa o valor direito que estava abaixo do antigo valor esquerdo como novo valor esquerdo
    novaRaiz.filhoDir = raiz #puxa o restante da arvore toda para cima
    novaRaiz.cor = raiz.cor #serah sempre negro (a raiz antiga era negra)
    raiz.cor = True #transforma a cor em vermelho para garantir a regra 5
    return novaRaiz

#quando ha uma quebra na propriedade 2 na rocao
def sobeVermelho(raiz):
    raiz.cor = True
    raiz.filhoEsq.cor = False
    raiz.filhoDir.cor = False

#recebe um noh e devolve se o noh eh vermelho
def verificaVermelho(noh):
    if noh == None:
        return False
    return noh.cor

#recebe um noh e devolve se o noh eh preto
def verificaPreto(noh):
    if noh == None:
        return True
    return noh.cor == False #se for true a compara eh false e devolve false

#recebe uma arvore
#devolve o endereco da nova arvore com o dado inserido
def insere(raiz, dado):
    if raiz == None:
        return noh(dado)
    elif dado < raiz.dado:
        raiz.filhoEsq = insere(raiz.filhoEsq, dado)
    elif dado > raiz.dado:
        raiz.filhoDir = insere(raiz.filhoDir, dado)
    else:
        return raiz
    #Verificadores se quebrou propriedades
    #Tem um noh e o filho direito eh vermelho, mas o filho esquerdo eh preto
    if verificaVermelho(raiz.filhoDir) and verificaPreto(raiz.filhoEsq):
        raiz = rotacionaEsquerda(raiz)
    #Tem um noh, o filho esquerdo eh vermelho e o filho esquerdo do filho esquerdo tambem eh vermelho
    if verificaVermelho(raiz.filhoEsq) and verificaVermelho(raiz.filhoEsq.filhoEsq):
        raiz = rotacionaDireita(raiz)
    #verifica quando a propriedade 5 eh quebrada e corrije ela
    if verificaVermelho(raiz.filhoEsq) and verificaVermelho(raiz.filhoDir):
        sobeVermelho(raiz)
    return raiz

#Funcao para garantir que a raiz central eh serah preta
#caso quando a raiz central da arvore termina como vermelha na insercao
#aumenta a altura da arvore quando isso acontece
def insereArvore(raiz, dado):
    raiz = insere(raiz, dado)
    raiz.cor = False
    return raiz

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


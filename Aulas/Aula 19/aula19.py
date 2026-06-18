
#Arvore B | Generalizacao da Arvore Binaria

#Pode ter varias chaves (dados) em um mesmo noh
#Pode ter mais de 2 filhos (cada ligação de duas chaves gera um filho)

#Vantagens: vai ter uma altura menor, permitindo percorre-la mais rapido
#Desvantagem: ao chegar em um determinado noh, precisa percorrer todo o noh para procurar o valor

#Valor aceitavel para quantidade de chaves em um unico noh: entre 50 a 2000

#A ideia eh alocar o numero de chaves que caiba em um bloco de memoria (memoria de armazenamento | HD ou SSD )
#Cada um dos nohs serah um arquivo e lendo poucos arquivos eh possivel armazenas diversos elementos

#---------------------------------------------------------------------------------------------------------------------------------
#1) Para cada noh 'x'
#       a) Em cada noh da arvore, havera um atributo (um inteiro) que indica o numero de chaves que serao armazendas no noh
#       b) As chaves serao armazenas de forma crescente
#               => x.key_a < x.key_b < x.key_c < ... < x.key_(n-1)
#       c) Deve-se guardar um boolenado chamado de leaf que se diz se aquele noh eh uma folha ou nao
#
#2) Cada noh interno 'x' tem x.(n+1) apontadores para os filhos
#       Filhos: x.c0, x.c1, ... , x.cn
#
#3) Se 'k' eh uma chave em 'x.c'
#       k0 < x.key0 < k1 < x.key1 < ... < x.key(n-1) < kn
#       Entre duas chaves, os filhos que estao entre as duas chaves devem ser valores que estao entre os valores das duas chaves
#
#4) Todas as folhas tem a mesma profundidade que eh a Altura 'h' da arvore
#       Significa que qualquer folha que eu queira ler possui exatamente a mesma distancia da raiz
#       Evidencia que eh uma arvore balanceada 
#
#5) Vai ter um valor 't' escolhido pela quantidade de chaves que caba em um determinado bloco
#       | Vai usar de fato para manter o balanceamento | => | Propriedade mais importante da Arvore B |
#       Dado um inteiro 't', todo noh - exceto a raiz - tem, pelo menos, (t-1) chaves
#       Se nao for uma folha, terah 't' filhos
#       Ou seja, se for decidido que haverah 5 chaves por blocos, todo noh deverah ter 5 chaves e 6 filhos
#       
#       Noh maximo: (2t-1) chaves e (2t) filho
#
#   Definicao: um noh eh dito cheio se tem (2t-1) chaves [seu limite superior estah cheio]
#---------------------------------------------------------------------------------------------------------------------------------

#Lembrar: um noh - exceto a raiz - tem, pelo menos (t-1) chave e (t) filhos
#         e no maximo (2t-1) chave e (2t) filhos
#Valor de 't' global para facilitar
t = 3
class node:
    def __init__(self):
        self.qtd_chaves = 0 #hokama usou self.n | quantidade de chaves armazenadas
        self.folha = True #booleano para dizer se eh uma folha ou nao
        self.chaves = [] #armazena o valor das chaves do noh
        self.filhos = [] #armazena os filhos que irao ramificar desse noh

#----------------------------
#Fazendo uma funcao de busca
#----------------------------

    

#Devolve o valor se encontrar e None caso contrário
def busca(arvore, valor):

    #caso base por seguranca
    if arvore == None:
        return None #se uma arvore vazia for um noh vazio, nao precisa

    #if valor < arvore.chave[0]:
        #se tiver, esta no primeiro filho

    #if valor > arvore.chave[arvore.qtd_chaves - 1]:
        #se tiver, esta no primeiro filho

    #for i in range(arvore.qtd_chaves - 1):
        #if valor < arvore.chave[i]:
            #se tiver, esta no filho i

    #while vai fazer a mesma funcao dos tres casos acima
    i = 0
    while i < arvore.qtd_chaves and valor > arvore.chaves[i]:
        i += 1
        
    #se tiver, esta no filho 'i' ou eh a propria chave
    #Encontrei o valor
    if i < arvore.qtd_chaves and valor == arvore.chaves[i]:
        return arvore.chaves[i]
    #Nao encontrei o valor, mas o noh eh uma folha
    elif arvore.folha == True:
        return None
    #Nao encontrei o valor, mas posso descer na arvore
    else:
        return busca(arvore.filhos[i], valor)
    

#----------------------------------------------------------------
#Contruindo uma arvore na mao para comecar a enteder a estrutura
#----------------------------------------------------------------

arvore = node()
arvore.chaves = [100, 200]
arvore.qtd_chaves = 2
arvore.folha = False
arvore.filhos = [node(), node(), node()]

arvore.filhos[0].chaves = [50, 75]
arvore.filhos[0].qtd_chaves = 2
arvore.filhos[0].folha = True #nao precisa, ja eh criado como true

arvore.filhos[1].chaves = [150, 175, 180]
arvore.filhos[1].qtd_chaves = 3
arvore.filhos[1].folha = True #nao precisa, ja eh criado como true

arvore.filhos[2].chaves = [250, 275]
arvore.filhos[2].qtd_chaves = 2
arvore.filhos[2].folha = True #nao precisa, ja eh criado como true

valor = busca(arvore, 175)
if valor == None:
    print("Nao encontrou 175")
else:
    print("Encontrou 175")

valor = busca(arvore, 900)
if valor == None:
    print("Nao encontrou 900")
else:
    print("Encontrou 900")

valor = busca(arvore, 100)
if valor == None:
    print("Nao encontrou 100")
else:
    print("Encontrou 100")

valor = busca(arvore, 18)
if valor == None:
    print("Nao encontrou 18")
else:
    print("Encontrou 18")


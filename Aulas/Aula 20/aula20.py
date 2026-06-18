# 1) Todo noh 'x' tem
#     a) x.n chaves
#     b) em ordem crescente
#     c) x.folha
#
# 2) Cada noh interno tem [x.n + 1] filhos
#
# 3) [k(i-1)] < chaves do filho < k(i)
#
# 4) Folhas tem mesma profundidade
#
# 5) Todo noh (exceto raiz) tem pelo menos [t-1] chaves e no maximo [2t-1] chaves
#     *-* t = altura
#
# OBS) um noh eh cheio se tem [2t - 1] chaves
#
# Principal objetivo 'Arvore B': reduzir o nmero de acessos no disco

#cada no, exceto a raiz, tem pelo menos t-1 chaves 
#e no máximo 2t-1 chaves e 2t filhos
t = 3

class node:
  def __init__(self):
    self.n = 0 #quantidade de chaves armazenadas
    self.folha = True
    self.chaves = []
    self.filhos = []

def imprime_arvore(raiz, nivel=0):
  for i in range(nivel):
    print("  ", end="")
  print(raiz.chaves)
  for filho in raiz.filhos:
    imprime_arvore(filho, nivel + 1)

def busca(x, k):
  i = 0
  while i < x.n and k > x.chaves[i]:
    i += 1
  if i < x.n and k == x.chaves[i]:
    return x.chaves[i]
  elif x.folha:
    return None
  else:
    #se tiver no disco 
    #le(x.filhos[i])
    return busca(x.filhos[i], k)

#sei que o filho 'indice_filho' tem [2t - 1 chaves]
def quebrar_filho(noh_pai, indice_filho):
  filho_novo = node()
  filho_quebrado = noh_pai.filhos[indice_filho]
  filho_novo.folha = filho_quebrado.folha

  #sobe chave do meio do noh | insere a mediana no noh pai
  noh_pai.chaves.insert(indice_filho, filho_quebrado.chaves[t-1]) #insere o valor na posicao deseja de move o restante para direita

  #inserindo os dados (chaves nos nohs corretos)
  filho_novo.chaves = filho_quebrado.chaves[t:] #copia os valores depois da mediana para o novo noh
  filho_quebrado.chaves = filho_quebrado.chaves[:t-1]

  #aloca o novo noh na posicao correta do pai
  noh_pai.filhos.insert((indice_filho + 1), filho_novo)

  if not filho_quebrado.folha:
    filho_novo.filhos = filho_quebrado.filhos[t:] 
    filho_quebrado.filhos = filho_quebrado.filhos[:t] 
  
  noh_pai.n = noh_pai.n + 1
  filho_novo.n = t - 1
  filho_quebrado.n = t - 1

  #Escrever no disco pai o 'filho_novo' e o 'filho_quebrado'

def insere_nao_cheio(noh_x, valor_quero_inserir):
  if noh_x.folha:
    i = 0
    while i < noh_x.n and noh_x.chaves[i] < valor_quero_inserir:
      i += 1
    #'valor_quero_inserir' deve ser inserido na posicao 'i'
    noh_x.chaves.insert(i, valor_quero_inserir)
    noh_x.n = noh_x.n + 1
  
  else:
    i = 0
    while i < noh_x.n and noh_x.chaves[i] < valor_quero_inserir:
      i += 1 #qual o filho que eu quero inserir o 'valor_quero_inserir'
    
    #verifica se o noh que eu vou inserir ja estah cheio
    if noh_x.filhos[i].n == (2*t - 1):
      quebrar_filho(noh_x, i)
      if noh_x.chaves[i] < valor_quero_inserir:
        i += 1

    insere_nao_cheio(noh_x.filhos[i], valor_quero_inserir)

def quebrar_raiz(noh_raiz):
  novo_noh_raiz = node()
  novo_noh_raiz.folha = False
  novo_noh_raiz.n = 0
  novo_noh_raiz.filhos.append(noh_raiz)
  quebrar_filho(novo_noh_raiz, 0)
  return novo_noh_raiz

def insere(noh_raiz, valor_inserido):
  if noh_raiz.n == (2*t - 1):
    noh_raiz = quebrar_raiz(noh_raiz)

  insere_nao_cheio(noh_raiz, valor_inserido)

  return noh_raiz

arvore = node()
arvore.chaves = [100, 200]
arvore.n = 2
arvore.folha = False
arvore.filhos = [node(), node(), node()]

arvore.filhos[0].folha = True
arvore.filhos[0].n = 5
arvore.filhos[0].chaves = [1, 6, 18, 33, 42]

arvore.filhos[1].folha = True
arvore.filhos[1].n = 3
arvore.filhos[1].chaves = [150, 175, 180]

arvore.filhos[2].folha = True
arvore.filhos[2].n = 2
arvore.filhos[2].chaves = [250, 275]

imprime_arvore(arvore)

quebrar_filho(arvore, 0)
imprime_arvore(arvore)
insere_nao_cheio(arvore, 5)
imprime_arvore(arvore)
insere_nao_cheio(arvore, 4)
imprime_arvore(arvore)
insere_nao_cheio(arvore, 3)
imprime_arvore(arvore)
insere_nao_cheio(arvore, 2)
imprime_arvore(arvore)
insere_nao_cheio(arvore, 7)
imprime_arvore(arvore)
insere_nao_cheio(arvore, 8)
imprime_arvore(arvore)
insere_nao_cheio(arvore, 9)
imprime_arvore(arvore)
insere_nao_cheio(arvore, 10)
imprime_arvore(arvore)
arvore = quebrar_raiz(arvore)
imprime_arvore(arvore)

insere(arvore, 11)
insere(arvore, 12)
insere(arvore, 13)
insere(arvore, 14)
insere(arvore, 15)
insere(arvore, 16)
insere(arvore, 17)
insere(arvore, 19)
insere(arvore, 20)
insere(arvore, 151)
insere(arvore, 152)
insere(arvore, 153)
insere(arvore, 154)
imprime_arvore(arvore)


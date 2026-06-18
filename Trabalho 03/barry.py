#Não mexa aqui.
import random
import time
MINIMO = 1
MAXIMO = 9_223_372_036_854_775_807
random.seed(42)  # Para garantir a reprodutibilidade dos testes

#----------------------------------------------------------------------------------------------------#

#SEU TRABALHO COMEÇA DAQUI PRA FRENTE
#VOCÊ PODE MODIFICAR A CLASSE NOH E CRIAR
#FUNÇÕES ADICIONAIS 

#Quando você estiver submetendo no RunCodes, mude para True
ESTOU_SUBMETENDO_NO_RUNCODES = False

#Arvore AVL

class noh:
  def __init__(self, dado):
    self.dado = dado
    self.esq = None
    self.dir = None
    self.altura = 0

def altura(raiz):
    if raiz == None:
        return -1
    return raiz.altura

def rotacaoDireita(raiz):
    noh_rotacao = raiz.esq
    raiz.esq = noh_rotacao.dir
    noh_rotacao.dir = raiz
    
    #a altura da raiz precisa ser calculado primeiro para poder atualizar os valores da altura
    raiz.altura = max(altura(raiz.esq), altura(raiz.dir)) + 1 

    #a altura noh_rotacao serah calculado depois com os valores atualizados da raiz
    noh_rotacao.altura = max(altura(noh_rotacao.esq), altura(noh_rotacao.dir)) + 1 
    
    return noh_rotacao
    
def rotacaoEsquerda(raiz):
    noh_rotacao = raiz.dir
    raiz.dir = noh_rotacao.esq
    noh_rotacao.esq = raiz
    
    #a altura da raiz precisa ser calculado primeiro para poder atualizar os valores da altura
    raiz.altura = max(altura(raiz.esq), altura(raiz.dir)) + 1

    #a altura noh_rotacao serah calculado depois com os valores atualizados da raiz 
    noh_rotacao.altura = max(altura(noh_rotacao.esq), altura(noh_rotacao.dir)) + 1 
    
    return noh_rotacao

#Funcao que se repete ao longo do codigo
#Facilita o obtencao do valor
#FB = Fator de Balanceamento | Deve estar entre {-1, 0, 1}
#Valores fora desse range passam a considerar a arvore como desbalanceada
def FB(raiz):
    return altura(raiz.esq) - altura(raiz.dir)

def insere(raiz, dado):
  ##recebe uma arvore e devolve o endereço da nova arvore com o dado adicionado
  if raiz == None:
        return noh(dado)
  
  #1o caso: dado menor que o dado da raiz
  if dado < raiz.dado:
      raiz.esq = insere(raiz.esq, dado)
      #verifica se esta desbalanceado na parte esquerda da arvore
      if FB(raiz) == 2:
          if dado > raiz.esq.dado:
              #insera o novo dado na noh direito da sub-arvore esquerda
              raiz.esq = rotacaoEsquerda(raiz.esq)
          raiz = rotacaoDireita(raiz)

  #2o caso: dado maior que o dado da raiz     
  elif dado > raiz.dado:
      raiz.dir = insere(raiz.dir, dado)
      #verifica se esta desbalanceado na parte direita da arvore
      if FB(raiz) == -2:
          #verificar se inseriu o dado no noh esquerdo da sub-arvore direita
          if dado < raiz.dir.dado:
              raiz.dir = rotacaoDireita(raiz.dir)
          raiz = rotacaoEsquerda(raiz)

  #3o caso: dado que jah estah na arvore 
  else:
      return raiz
    
  #corrigindo a altura da raiz apos a insercao
  raiz.altura = max(altura(raiz.esq), altura(raiz.dir)) + 1
  return raiz

  
def em_ordem(no):
  ##Imprime os dados da árvore em ordem crescente
  if no == None:
    return
  em_ordem(no.esq)
  print(no.dado, end=' ')
  em_ordem(no.dir) 

def recursao_mais_proximo(no, valorSorteado, valorMaisProximo, melhorDistancia):
  #Caso base: encontrou uma folha
  #retorna o melhor valor encontrado
  if no is None:
      return valorMaisProximo

  #Calculo do range de distância entre o dado do noh atual da recursao e o valor sorteado.
  distanciaAtual = abs(no.dado - valorSorteado)

  #Range de distância menor que o registrado, atualiza o valor do dado e do range
  if distanciaAtual < melhorDistancia:
      valorMaisProximo = no.dado
      melhorDistancia = distanciaAtual
  
  elif distanciaAtual == melhorDistancia: 
    #escolha do menor valor (critério de desempate
    if no.dado < valorMaisProximo:
      valorMaisProximo = no.dado
      melhorDistancia = distanciaAtual
  
  #1o caso: Busca recursiva na subárvore esquerda do noh atual
  if valorSorteado < no.dado:
    return recursao_mais_proximo(no.esq, valorSorteado, valorMaisProximo, melhorDistancia)

  #2o caso: Busca recursiva na subárvore direita do noh atual.
  elif valorSorteado > no.dado:
    return recursao_mais_proximo(no.dir, valorSorteado, valorMaisProximo, melhorDistancia)

  #3o caso: valor do dado do noh atual igual ao valor sorteado
  #Retorna o próprio valor do dado e encerra a recursao
  else:
    return no.dado

def encontra_mais_proximo(no, valorSorteado):
  ##Encontra o valor mais próximo de x na árvore
  #Considera inicialmente que o valor mais próximo como o dado da raiz da árvore
  valorMaisProximo = no.dado
  #Calcula o range de distância entre o valor da raiz e o valor sorteado
  #Considera tambem a melhor distancia como o  
  #range de distância entre o valor da raiz e o valor sorteado.
  melhorDistancia = abs(no.dado - valorSorteado)

  #Chamada da funcao auxiliar recursiva da funcao "encontra_mais_proximo"
  #Feito para nao alterar a parte do codigo estabelecida como não podendo ser alterada
  #Faz a busca recursiva pelo valor de range mais próximo com o valor sorteado em toda a arvore ALV
  return recursao_mais_proximo(no, valorSorteado, valorMaisProximo, melhorDistancia)

#----------------------------------------------------------------------------------------------------#

## A PARTIR DAQUI NÃO MUDE NADA.
## PARTES DESTE CÓDIGO ESTÃO PROPOSITALMENTE
## INEFICIENTES PARA DEIXAR O PROBLEMA MAIS DIFÍCIL.

##Não mexa aqui.
def inicializa_arvore(n):
  numeros = random.sample(range(MINIMO, MAXIMO), n)
  #Essa linha de baixo é só para deixar o problema
  #mais difícil. Deixe assim.
  numeros.sort()
  raiz = None
  for num in numeros:
    raiz = insere(raiz, num)
  return raiz

def insere_novos_numeros(arvore, n):
  numeros = random.sample(range(MINIMO, MAXIMO), n)
  for num in numeros:
    arvore = insere(arvore, num)
  return arvore


nivel = int(input("Digite o nivel do jogo 1-fácil, 2-normal, 3-difícil, 4-insano: "))
if nivel == 1:
  MAXIMO = 100
  n = 5
elif nivel == 2:
  MAXIMO = 1000
  n = 100
elif nivel == 3:
  n = 5
else:
  n = 50000

arvore = inicializa_arvore(n)
print("\nNúmeros inseridos no jogo:")
if not ESTOU_SUBMETENDO_NO_RUNCODES:
  em_ordem(arvore)
x = random.randint(MINIMO, MAXIMO)
print(f"\n\nQual o valor mais próximo de {x} digite -1 para sair:")

inicio = time.time()
chute = int(input(""))
print()
while chute >= 0:
  #Não é eficiente ficar encontrando o mais próximo
  #toda vez, mas está assim para deixar o problema mais difícil.
  #Deixe assim.
  mais_proximo = encontra_mais_proximo(arvore, x)
  if chute == mais_proximo:
    fim = time.time()
    tempo = fim - inicio
    print(f"Parabéns! Você acertou! O número mais próximo de {x} é {mais_proximo}.")
    if not ESTOU_SUBMETENDO_NO_RUNCODES:
      print(f"Você levou {tempo:.2f} segundos.")
    arvore = insere_novos_numeros(arvore, 3)
    
    if not ESTOU_SUBMETENDO_NO_RUNCODES:
      print("\n**************************")
      print("Números inseridos no jogo:")
      em_ordem(arvore)
    x = random.randint(MINIMO, MAXIMO)
    print(f"\n\nQual o valor mais próximo de {x}:")
    inicio = time.time()
    chute = int(input(""))
  else:
    chute = int(input(f"\nErrou! {chute} não é a resposta!\nTente novamente: "))

print("Saindo!")  

  
  
  
  
  
  
  
  
  
  
  
  
  
  
  

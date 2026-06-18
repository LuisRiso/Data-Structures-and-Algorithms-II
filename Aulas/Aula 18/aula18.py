#FB(n) pertence {-1, 0, 1}
#FB(n) = Hesq - Hdir

#Noh que nao tem filhos tem altura 0
#Arvore vazia tem altura -1

#Tanto a insercao quanto a busca sao O(H) | 'H' = altura da arvora
#Se a altura eh O(n) temos um problema
#Quero mostrar que minha altura eh O(log n)

#-----------------------------------------------------------------------------------------#

#Queremos mostrar que a altura de uma arvore AVL com 'n' nohs eh O(log n)
#Lema 01: uma arvore AVL de altura 'k' tem pelo menos 2^(k/2 + 1) - 1

#Prova: Inducao em 'k'
#Seja f(k) a quantidade minima de nohs em uma arvore de altura k

#Caso base:
#f(0) = 2^(0/2 + 1) - 1 = 1
#f(1) = 2^(1/2 + 1) - 1 = 2^(3/2) - 1 = 1,83 = 2

#Hipotese de inducao: o lema vale para altura < k
#Quero provar que f(k) eh maior ou igual 2^(k/2 + 1) - 1
#f(k) >= f(k-1) [sub-arvore direita] + f(k-2) [sub-arvore direita] + 1 [raiz] || (k-1) e (k-2) sao os valores para ficarem dentro do FB e ser ainda uma arvore balanceada
#f(k) >= f(k-2) + f(k-2) + 1 || diminuiu um pouco a altura
#f(k) >= (2^(k-2/2 +1) - 1) + (2^(k-2/2 +1) - 1) + 1
#f(k) >= 2^(k/2 + 1) - 1 

#-----------------------------------------------------------------------------------------#

#Teorema: uma arvore AVL com n nohs tem altura O(log n)

#Temos: n >= f(k) >= 2^(k/2 + 1) - 1 
#Fazendo o calculo, chegamos em: 2*log(n+1) - 2 >= k
#Eliminando as constantes: log(n) >= k | Logo, k pertence a O(log n)
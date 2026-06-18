#Dado Complexo: Dicionario

#Dicionario -> guarda pares de chave e valor -> igual a uma tabela hash
#O dicionario no python eh de fato implementado com uma tabela hash
#Criando um dicionario
dicio_girias = {
    "gg": "good game",
    "hs": "head shot",
    "fb": "first blood",
    "smokar": "soltar fumacinha",
    "pinar": "errar todos os tiros"
}
print(dicio_girias["gg"])
dicio_girias["dronar"] = "soltar um drone"
print(dicio_girias.get("dronar"))

#A chave da biblioteca deve ser obrigatoriamente 
#um objeto imutavel e hashavel (hashable) [consegue aplicar uma funcao de hash]

dicio_girias[1] = "um" #numero eh imutavel e hashavel

dicio_girias[(2,3)] = "dois tres" #tupla eh imutavel e hashavel

#dicio_girias[("gg","hf")] = "doog game, have fun" #lista nao eh imutavel e hashavel, nao funciona

#Objeto imutavel, mas nao hashavel --> Tupla que possuem uma lista dentro
#dicio_girias[(1,[2,3])] = "oi" 

#Operacoes no dicionario -> Buscar no dicionario
print("dronar" in dicio_girias) #O(1)
print("ns" not in dicio_girias) #O(1)

#Iterar (buscar) todos os itens
#Tabela Hash nao eh boa em buscar todos os itens
#Mesmo que tenha poucos elementos na tabela hash precisa percorrer ela inteira
for (k,v) in dicio_girias.items():
    print(f"chave - {k} | valor - {v}") #f string - string formatada

#listar todas as chaves do dicionario
list[dicio_girias.keys()]

#listar todos os valores do dicionario
list[dicio_girias.values()]

#Funcao popitem: Tira do dicionario o ultimo par (chave, valor) do dicionario e te devolve o par
#Isso remove esses valores do dicionario (necessario tomar cuidado)
print(dicio_girias.popitem())

novo_dicio = {
    "ns": "nice shoot",
    "TR": "terroristas",
    "CT": "contra-terroristas",
    "pinar": "hokama"
}

#atualizar o dicionario com termos de outro dicionario
#nao ha garantia da ordem em que os valores serao inseridos
dicio_girias.update(novo_dicio)
for (k,v) in dicio_girias.items():
    print(f"chave - {k} | valor - {v}")

#verificar quantos elementos ha no dicionario
print(len(dicio_girias))

#limpar os elementos do dicionario
dicio_girias.clear()
print(len(dicio_girias))

#Diferenca entre dicionario e tabela hash
#Ambas fazem a mesma funcao
#A tabela hash eh implementada no python quando voce quer aplicar algo mais especifico

#----------------------------------------------------------------------------------------------------------------#

#Dado Complexo: Conjuntos (objeto matematico)

#Conjunto nao ordenado de qualquer coisa (qualquer elementos)
#Nao vai estar na ordem inserida e sem repeticoes
#Os objetos precisam ser hashaveis nos conjuntos
#Os conjuntos sao mutaveis
#Nao eh possivel utilizar um conjunto como uma chave para um dicionario

s1 = {5, 4, 3, 2, 1} #maneira de inserir no conjunto e inserindo diretamente
s2 = set([2, 4, 6, 8, 10]) #outra maneira de implementar eh usando a funcao set e passando algum objeto iteravel

print(s1)

#Possivel usar as funcoes da matematica nos conjunto
print(1 in s1)
print(1 in s2)

#Uniao de conjuntos
print(s1 | s2) #pipe = | -> usado para unir o conjunto
print(s1.union(s2)) #outra maneira de unir conjuntos
#Cria um novo conjunto que tem a uniao dos dois conjuntos

#Interseccao de conjuntos
print(s1 & s2) #usado para interseccao dos conjuntos
print(s1.intersection(s2)) #outra maneira de interseccao dos conjuntos
#Cria um novo conjunto que tem os valores que estao em ambos os conjuntos

#Diferenca de conjuntos
print(s1 - s2)
print(s1.difference(s2))
#Cria um novo conjunto com os valores de s1 que nao estao em s2
#operacao nao simetrica (a ordem dos fatores altera o resultado final)

#Diferenca simetrica
#Devolve o que tem em um ou em outro, mas nao em ambos
print(s1 ^ s2)
print(s1.symmetric_difference(s2))

#Verificar se eh subconjunto e superconjunto
print(s1.issubset(s2)) #verifica se s1 e subconjunto de s2
print(s1 <= s2)

s3 = {1, 2}
print(s3 <= s1)

print(s1.issuperset(s3)) #verifica se s1 eh o conjunto "mae" (super conunjunto) de s3
print(s1 >= s3)

#adiciona elementos no conjunto
s1.add(6)
print(s1)

#remove elemento do conjunto
s1.remove(3)
print(s1)

s1.pop() #remove um elemento arbitrario (aleatorio) do conjunto
print(s1)

#Por regra: nao eh possivel utilizar um conjunto como uma chave para um dicionario
#Burlando a incapacidade de inserir um conjunto em um dicionaro
#Utilizando |frozenset| -> torna um conjunto imutavel
f1 = frozenset([1, 2, 3, 4, 5]) #cria um conjunto com uma lista
f2 = frozenset({2, 4, 6, 8, 10}) #cria um conjunto com outro conjunto
print(f1)
print(f2)

#Eh possivel utilizar quase todas as operacoes do conjunto
print(f1 | f2)
print(f1 & f2)
#...
#nao pode usar funcoes de adicao como add por ser imutavel agora

dicio_girias[f1] = "f1"
print(dicio_girias[f1])

#----------------------------------------------------------------------------------------------------------------#

#Outros dados que nao sao inerentes do python, mas podem ser utilizado pela biblioteca collections

#from collections
#namedTuples (permite nomear tuplas)
#defaultDict (dicionario que quando nao acha a chave devolve um valor padrao ao inves de um erro)
#orderedDict (dicionario que mantem a ordenacao como foi inserido)
#Chainmap
#Counter
#UsarDict (quando voce quer implementar seu proprio dicionario)
#deque
#...
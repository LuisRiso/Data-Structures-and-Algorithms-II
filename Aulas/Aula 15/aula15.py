#quer um jeito de calcular um valor de hash que seja unico para cada valor
#sabe-se que seria muito dificil e muito custoso
#vai fazer uma funcao de hash que seja perfeita somente para os 3 primeiro caracteres do nome
#quer fazer um buscador de similaridade

class HashTable:
	def __init__(self, size):
		self.size = size #tamanho da tabela hash
		self.slots = [[] for i in range(size)] #valores que serão alocados em cada lista da tabela
		
	def hash(self, s): #calculo da funcao hash
		mult = 1 #peso 1 para o primeiro caracter do nome
		hash_value = 0
		
		#no loop vai pegar apenas os 3 primeiros caracteres da string
		for c in s[:3]: #para cada caracter da chave na tabela asc multiplica pelo multiplicador do caracter
			c = c.lower()
			hash_value += (123**mult) * ord(c) #recebe um único caractere como argumento e retorna um inteiro representando o ponto de código Unicode (ASC II)
			mult += 1 #cada caracter adiciona mais um peso ao multiplicador
		
		return hash_value
		
	def put(self, key):
		hv = self.hash(key[0]) % self.size #fornece a posicao entre 997 slots possiveis
		#supor que todo put é diferente
		self.slots[hv].append((key)) #a tabela hash estah armazenando apenas a chave (nome do invocador) e nao ha valor
	
	def get(self, key):
		hv = self.hash(key) % self.size #fornece qual slots a chave estah
		
		for k in self.slots[hv]: #vai pesquisar em cada valor da lista se a chave estah nela
			if key[:3] == k[0][:3]:
				#return key
				return self.slots[hv] #retorna o vetor da hash table com 
		
		return None

Table = HashTable(997) #eh legal a tabela hash ser um numero primo para evitar algum possivel vies

"""
'a': ['4', '@'],
'e': ['3'],
'i': ['1', '!'],
'o': ['0'],
's': ['5', '$'],
'h': ['#'],
'k': ['<', 'x'],
"""

def alteracaoCaracteres(nome):
	nomeAlterado = ''
	for c in nome[:3]:
		c = c.lower()
		match c:
			case '4' | '@':
				nomeAlterado += 'a'
			case '3':
				nomeAlterado += 'e'
			case '1' | '!':
				nomeAlterado += 'i'
			case '0':
				nomeAlterado += 'o'
			case '5' | '$':
				nomeAlterado += 's'
			case '#':
				nomeAlterado += 'h'
			case '<' | 'x':
				nomeAlterado += 'k'
			case _:
				nomeAlterado += c
	nomeAlterado += nome[3:]
	return nomeAlterado
		
nomes_invocadores = []
with open("invocadores.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        nome = linha.strip() 
        if nome:
            nomeAlterado = alteracaoCaracteres(nome)
            Table.put((nomeAlterado, nome))
	
#for k in Table.slots[:5]:
#    print(k)



nome_busca = input()

while nome_busca != "-1":
	nome_busca = alteracaoCaracteres(nome_busca)
	resultado = Table.get(nome_busca)
	if resultado:
		string = nome_busca[:3]
		for c in resultado:
			if c[0][:3] == string:
				print(f"Nome encontrado: {c[1]}")
	else:
		print("Nome não encontrado.")
		nome_busca = input()
	nome_busca = input()






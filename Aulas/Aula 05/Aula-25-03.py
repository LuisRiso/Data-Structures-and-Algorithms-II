class HashItem:
	def __init__(self, key, value):
		self.key = key
		self.value = value
	
class HashTable:
	def __init__(self, size):
		self.size = size
		self.slots = [None for i in range(size)]
		self.count = 0
		
	def hash(self, s):
		mult = 1
		hash_value = 0
		for c in s:
			hash_value += mult * ord(c)
			mult += 1
		return hash_value	
	
	def growth(self):
		new_table = HashTable(self.size * 2)
		for i in range(0, self.size):
			if self.slots[i] != None:
				new_table.put(self.slots[i].key, self.slots[i].value)
		self.size = self.size * 2
		self.slots = new_table.slots
		
	def check_growth(self):
		fator_carga = self.count / self.size
		if fator_carga > 0.65:
			print("aumentando o tamanho da tabela")
			self.growth()
		
	def put_quad(self, key, value):
        #Formula do calculo: hv = hv + i² mod size
		hi = HashItem(key, value)
		hv = self.hash(key) % self.size
		pos = hv #hv hash value
		i = 1
		while self.slots[pos] != None:
			pos = (hv + i * i) % self.size
			i = i + 1	
		self.slots[pos] = hi
		self.count += 1
		self.check_growth()
		
	def get_quad(self, key):
		hv = self.hash(key) % self.size
		pos = hv
		i = 1
		while self.slots[pos] != None:
			if self.slots[pos].key == key:
				return self.slots[pos].value
			pos = (hv + i * i) % self.size
			i = i + 1
		return None
	
	def hash2(self, key):
		num = self.hash(key)
		return 5 - (num % 5)
	def put_doublehash(self, key, value):
        #Formula do calculo: hv = hv + i * hash2(key) % size
		hi = HashItem(key, value)
		hv = self.hash(key) % self.size
		pos = hv #hv = hash value
		i = 1
		while self.slots[pos] != None:
			pos = (hv + i * self.hash2(key)) % self.size
			i = i + 1	
		self.slots[pos] = hi
		self.count += 1
		self.check_growth()
		
	def get_doublehash(self, key):
		hv = self.hash(key) % self.size
		pos = hv
		i = 1
		while self.slots[pos] != None:
			if self.slots[pos].key == key:
				return self.slots[pos].value
			pos = (hv + i * self.hash2(key)) % self.size
			i = i + 1
		return None
	
	def __setitem__(self, key, value): #funcao que chama a chave e o valor para uma tabela hash
		self.put_doublehash(key, value)          #Exemplo: Table["ferreira"] = 2024002613
	def __getitem__(self, key):
		return self.get_doublehash(key)
	
    	
#Sondagem Quadratica

#Calcula para qual linha da tabela inserir quando jah ha um valor na posicao calculada da chave
#Formula do calculo: hv = hv + i² mod size
#Exemplo
#Chave: 15
#Indicou a posicao 1 da tabela
#Chave: 22
#Tamanho Tabela 6
#A chave indica a tabela na posicao 1
#Jah ha um valor ocupado, calcula-se a posicao
#hv = 1 + 1² mod 7 = 2 (posicao tabela) -> aloca na posicao calculada
#Chave 29
#A chave indica a tabela na posicao 1
#Jah ha um valor ocupado, calcula-se a posicao
#hv = 1 + 2² mod 7 = 5 (posicao tabela) -> aloca na posicao calculada

#Vantagem Sondogem Quadratica
#Melhor distribuição dos valores na tabela

#O codigo eh criado de forma a receber uma sequencia de caracteres
Table = HashTable(11)

Table.put_doublehash("hokama", "c1130")
Table.put_doublehash("ferreira", 2024002643)
Table.put_doublehash(['h','o','k'], "oi") #mesmo valor de hash, mas objetos diferentes
#Table.put("get", "ou") #mesmo valor de hash, mas objetos diferentes

print("Double Hash")
print(Table.get_doublehash("hokama"))
print(Table.get_doublehash("ferreira"))
print(Table.get_doublehash(['h','o','k']))

#Double Hashing

#Nao resolve outro vies (problema) que a sondagem linear tambem nao resolve
#Se as chaves forem iguais, ele farah a mesma sequencia quadratica
#Se houve dados enviasados, isso pode causar problemas tendo que percorrer todas as casas novamente
#Resolvendo o problema: utilizando duas funcoes de hash que deem valores diferentes e que sejam diferentes

#Solucao do livro: hash2 = primo - (key % primo)
#primo --> tem que ser menor que size
#ideia do primo: deslocar a posicao de que uma chave desloca de uma posicao a outra

#funcao 1: hv = key % 7
#funcao 2: hv = hv + i * hash2(key) % size | #hash2 = primo - (key % primo)
#muda significativamente o comportamento da tabela

#Maneira como quer que seja feito para poder utilizar como dicionario depois	
Table["okama"] = 2024002734
print(Table["okama"])
Table["pijama"] = "walter"
print(Table["pijama"])

#Utilizando uma lista de Python
#Cada posicao da tabela, ao inves de possui um valor, armazena uma lista
#precisa ter uma chave um valor na posicao

Table = HashTable(11)

Table.put_quad("hokama", "c1130")
Table.put_quad("ferreira", 2024002643)
Table.put_quad(['h','o','k'], "oi") #mesmo valor de hash, mas objetos diferentes
#Table.put("get", "ou") #mesmo valor de hash, mas objetos diferentes

print(Table.get_quad("hokama"))
print(Table.get_quad("ferreira"))
print(Table.get_quad(['h','o','k']))
	
	
	
	
		
		
		
		
		
		























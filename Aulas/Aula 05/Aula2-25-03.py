#class HashItem:
#	def __init__(self, key, value):
#		self.key = key
#		self.value = value
	
class HashTable:
	def __init__(self, size):
		self.size = size
		self.slots = [None for i in range(size)]
	
	def hash(self, s):
		mult = 1
		hash_value = 0
		for c in s:
			hash_value += mult * ord(c)
			mult += 1
		return hash_value
	
	#supor que todo put eh diferente
	#nao vai precisar se preocupar do caso de ter que atualizar o valor da chave
	def put(self, key, value):
		hv = self.hash(key) % self.size
		self.slots[hv].append((key, value))

	def get(self, key):
		hv = self.hash(key) % self.size
		for (k, v) in self.slots[hv]:
			if key == k:
				return v
		return None
	
	def __setitem__(self, key, value): 
		self.put(key, value)    
		      
	def __getitem__(self, key):
		return self.get(key)

Table = HashTable(11)
Table["okama"] = 2024002734
print(Table["okama"])
Table["pijama"] = "walter"
print(Table["pijama"])
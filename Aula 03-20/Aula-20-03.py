#Tabela Hash Continuacao

#Ideia da tabela hash --> gastar uma quantidade limitada de memoria
#Ter uma memoria razoavel
#Estah interessado em conseguir fazer consultar em tempos O(1) [tempo constante]

#Funcao ORD => passa um caractere e ela te devolve um valor [correspondente a Tabela ASC]
#Funcao ORD => recebe apenas um caractere

#Funcao MAP => recebe uma outra funcao e uma sequencia
#Funcao MAP => eh um iterador que vai andando pela funcao aplicando nos elementos da sequecia

#Funcao SUM => irah somar os valores dos elementos gerados na map

#EX: sum(map(ord, "hokama")) => gera um objeto e que os elementos serao somados
print(sum(map(ord, "hokama"))) #Resultado: 625

#Possivel problema: gerar uma outra chave que tenha o mesmo valor
#Ex: sum(map(ord, "joiama"))
print(sum(map(ord, "joiama"))) #Resultado: 625

#Possivel jeito de resolver: fazer a tabela grande o bastante para a string ter sua posicao
#Vai multiplicar cada valor pela posicao que ele estah na string
# h - 104 x 1 = 104
# o - 111 x 2 = 222
# k - 107 x 3 = 321
# ...

#Funcao para multiplicar o valor ASC da string pela posicao do caractere na string
def hashFunction(s):
    mult = 1
    hash_value = 0
    for c in s:
        hash_value += mult * ord(c)
        mult += 1
    return hash_value

print(hashFunction("hokama")) #Resultado: 2162
print(hashFunction("joiama")) #Resultado: 2158

#Ideia quando cria uma funcao hash => os valores das string devem ser os mais espalhados possiveis
#Particularmente: pode depender do contexto para o que voce estah criando a tabela
#Ex: tabela hash para guardar CEPs
#Pode ser usado hash para verificiação de textos também => visualizar se os textos nao foram corrompidos/alterados
#pega o texto e aplica a funcao hash para obter o valor (chave) hash

#Funcao de hash perfeita: sempre darah um valor diferente nas chaves
#Funcoes de hash perfeitas tendem a ser ineficientes por conta do tamanho da chave necessaria
#Nao iremos trabalhar com funcoes de hash perfeitas

#Implementando uma tabela hash

#cria uma classe de tabela hash
class HashItem:
    def __init__(self, key, value):
        self.key = key
        self.value = value

class HashTable:
    def __init__(self, size):
        self.size = size #tamanho total
        self.slots = [None for i in range(size)] #array para alocar os itens da tabela
        self.count = 0 #quantidade de valores contidos na tabela no momento

    def hash(self, s):
        mult = 1
        hash_value = 0
        for c in s:
            hash_value += mult * ord(c)
            mult += 1
        return hash_value
    
    #Funcao para aumentar a tabela quando necessario
    #Quando chamar a funcao, a tabela dobra de tamanho
    def growth(self):
        new_table = HashTable(self.size * 2)
        #problema da conta abaixo, como o size aumentou a posicao do valor da tabela serah alterado
        #funcao pouco eficiente
        for i in range(0, self.size):
            if self.slots[i] != None:
                new_table.put(self.slots[i].key, self.slots[i].value)

    def check_growth(self):
        fator_carga = self.count/self.size
        if fator_carga > 0.65:
            print("aumentando o tamanho da tabela")
            self.growth()
                

    #Funcao para alocar valores na tabela
    def put(self, key, value):
        #hashItem
        hi = HashItem(key, value)
        
        #hashValue
        hv = self.hash(key) % self.size #vai tirar o modulo com o tamanho da tabela para estar entre os valores da tabela
        
        #Definindo modo de alocacao da tabela
        #Irah definir como resolver os conflitos da tabela hash nesse momento
        #Nesse exemplo, iremos de Linear Probin [Sondagem Linear]
        #slots => nome da tabela
        
        #nao vai funcionar se a tabela estiver cheia
        while self.slots[hv] != None:
            hv = (hv + 1) % self.size #quando o valor for maior que o tamanho da tabela ira "reiniciar" a contagem para "
            #TODO verificar se o valor jah nao existe

        self.slots[hv] = hi
        self.count += 1
        self.check_growth()

    #Funcao para buscar na tabela
    #Recebe a chave e devolve o valro
    def get(self, key):
        hv = self.hash(key) % self.size
        while self.slots[hv] != None:
            if self.slots[hv].key == key:
                return self.slots[hv].value
            hv = (hv + 1) % self.size
        return None


Table = HashTable(11)
Table.put("hokama", "c1130")
Table.put("diogo", "bla")
Table.put("julia", "ble")
Table.put("laura", "bli")
Table.put("pedro", "blo")
Table.put("ad", "blu")
Table.put("ga", "blue")
Table.put("ga1", "blue")
Table.put("ga2", "blue")
Table.put("ga3", "blue")
Table.put("ga4", "blue")
Table.put("ga5", "blue")
Table.put("ga6", "blue")
Table.put("ga7", "blue")
Table.put("ga8", "blue")
Table.put("ga9", "blue")

print(Table.get("hokama"))
print(Table.get("diogo"))
print(Table.get("julia"))
print(Table.get("laura"))
print(Table.get("pedro"))
print(Table.get("henrique"))
print(Table.get("ga"))
print(Table.get("ad"))

#Alunos: Camily Victal Finamor - 2024001197 / Luis Gustavo Riso Santos - 2024002372
#Trabalho 1 da disciplina Algoritmos e Programação II
#------------------------------------------------------------------------------------------------------------------------------------------

#ÁRVORE BINÁRIA E CRIAÇÃO DOS NÓS
class Node:
    def __init__(self, hashitem):
        self.hashitem = hashitem #O dado que entra no nó é o item hash (par de chave e valor)
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self, hashitem):
        node = Node(hashitem)
        self.root = node

    def insert(self, hashitem):
        node = Node(hashitem) #Para inserir um elemento na arvore, cria um nó com o item hash (par de chave e valor)
        if self.root is None: #se o noh raiz eh none, transforme o noh no noh raiz
            self.root = node
            return self.root
        else:
            current = self.root
            parent = None
            while True:
                parent = current
                if node.hashitem.key < parent.hashitem.key: #Compara alfabeticamente as chaves 
                    current = current.left
                    if current is None:
                        parent.left = node
                        return self.root
                else:
                    current = current.right
                    if current is None:
                        parent.right = node
                        return self.root
                    
    def preOrder(self, root):
        if root is None:
            return
        print(f"{root.hashitem.key}")
        for item in root.hashitem.dado:
            if isinstance(item, dict):
                print(f"{item['nome']}: {item['quantidade']}")
            else:
                print(f"{item}")
        self.preOrder(root.left)
        self.preOrder(root.right)
        
    def search(self, key):
        current = self.root
        while current is not None:
            if current.hashitem.key == key:
                return current
            elif current.hashitem.key > key:
                current = current.left
            else:
                current = current.right
        return None
    

#------------------------------------------------------------------------------------------------------------------------------------------

#TABELA HASH
class HashItem: 
    def __init__(self, key, dado):
        self.key = key 
        self.dado = dado 

class HashTable: 
    def __init__(self):
        self.slots = [None for i in range(29)] 
        
    def hash(self, s): 
        mult = 1
        hash_value = 0
        for c in s:
            hash_value += mult * ord(c)
            mult += 1
        return hash_value

    def put(self, key, value):
        hv = self.hash(key) % 29
        if self.slots[hv] is None:
            self.slots[hv] = BinaryTree(HashItem(key, value))
        else:
            existing = self.slots[hv].search(key)
            if existing:
                existing.hashitem.dado.extend(value)
            else:
                self.slots[hv].insert(HashItem(key, value))

    def get(self, key): 
        hv = self.hash(key) % 29
        if self.slots[hv] is not None: 
            node = self.slots[hv].search(key)
            if node:
                print(f"{key}")
                for item in node.hashitem.dado:
                    if isinstance(item, dict): #pesquisa r_ vai imprimir os itens e suas quantidade
                        print(f"Ingrediente: {item['nome']}: {item['quantidade']}")
                    else: #pesquisa i_ Vai imprimir a receita
                        print(f"Receita: {item}")
                return node
        print(f"{key}\nNão encontrado")
        return None

    def printTable(self):
        for i in range(0, 29):
            if self.slots[i] == None:
                continue
            else:
                self.slots[i].preOrder(self.slots[i].root)

#------------------------------------------------------------------------------------------------------------------------------------------

#Itens a serem resolvidos:
# - criação das tabelas, pois tem que criar duas simultaneamente (uma em que as receitas são chaves e a outra em que os itens são chaves e as receitas valores)
# - implementar os comandos que o hokama pediu para fazer as buscas e imprimir as receitas e itens
# - implementar os casos em que o item ou receita não existe na tabela (tem que imprimir o nome do elemento procurado e um 'Não encontrado')

if __name__=="__main__":

    TabelaReceita = HashTable()
    TabelaItens = HashTable()

    #totalmente associada a leitura craft.txt
    dados = []
    key = input("Nome da receita (ou 'exit' para sair): ")

    while key != "exit":
        if key == "p r":
            TabelaReceita.printTable()
            key = input("Nome da receita (ou 'exit' para sair): ")
            continue

        if key == "p i":
            TabelaItens.printTable()
            key = input("Nome da receita (ou 'exit' para sair): ")
            continue

        if len(key) > 2 and key[:2] == "r ":
            chave = key[2:].strip()
            TabelaReceita.get(chave)
            key = input("Nome da receita (ou 'exit' para sair): ")
            continue

        if len(key) > 2 and key[:2] == "i ":
            chave = key[2:].strip()
            TabelaItens.get(chave)
            key = input("Nome da receita (ou 'exit' para sair): ")
            continue
        

        print("Digite os ingredientes (pressione ENTER para encerrar):")

        while True:
            ingrediente = input("Nome do ingrediente: ")
            if ingrediente == "":
                break
            quantidade = input("Quantidade: ")
            elemento = {
                "nome": ingrediente,
                "quantidade": quantidade
            }
            dados.append(elemento)

        TabelaReceita.put(key, dados)
        for ingrediente in dados:
            TabelaItens.put(ingrediente["nome"], [key])
        
        key = input("Nome da próxima receita (ou 'exit' para sair): ")
        dados = []

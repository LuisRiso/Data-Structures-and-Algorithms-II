import csv

def parse_percent(value):
    return float(value.strip('%')) #retira a porcentagem dos dados e transforma o valor da porcentagem (era uma string) como um float

def parse_float(value):
    return float(value) #transforma o valor da string lida com o valor para um float

def carregar_dados_csv(caminho_arquivo):
    
    dados = [] #lista vazia que armazena dados dos champions
    
    with open(caminho_arquivo, newline='', encoding='utf-8') as csvfile: #comando para abertura do arquivo colocando na variavel csvfile
        leitor = csv.reader(csvfile) #declara o apontador do arquivo para leitura (especializado em ler arquivos csv)
        #o apontado começa a leitura na primeira posicao da linha e depois de ler vai para a proxima linha ou caracter a depender a leitura
        cabecalho = next(leitor) #armazena a primeira linha em uma variavel e passa para a proxima linha (a linha ja vem como uma lista)
        #dados.append(cabecalho) se quiser manter o cabeçalho

        #looping para a leitura de apenas um campeao por vez ate o final das linhas do arquivo csv
        for linha in leitor: #iniciar a leitura das linhas restantes
            nome = linha[0] #olha para a primeira informacao da lista da linha atual (linha[0])
            roles = [r.strip() for r in linha[1].split(',')]  # ['Mid', 'Top'], por exemplo #quebra os valores por virgula na posicao 1 do vetor da linha
            pickrate = parse_percent(linha[2])
            winrate = parse_percent(linha[3])
            banrate = parse_percent(linha[4])
            kills = parse_float(linha[5])
            deaths = parse_float(linha[6])
            assists = parse_float(linha[7])
            pentakills = parse_float(linha[8])

            dados.append([nome, roles, pickrate, winrate, banrate, kills, deaths, assists, pentakills])
    
    return dados

#Algoritmo de Ornacao Linear
#Radix-Sort - O(n) --> Vai receber 4 digitos para serem ordenados
#Recebe uma lista e por qual digito deve ordenar
#1 eh o digito menos significativo
def CountingSortDigito(dadoskda, casaDigitos):
    B = [None for _ in range(0, len(dadoskda))]
    C = [0 for _ in range(0, 10)] #vai de 0 ate 9

    #print("Soma C")
    for linhaDados in dadoskda:
        indice = (linhaDados[9] // (10**casaDigitos)) % 10
        C[indice] += 1
        #print(f"C[{indice}] = {C[indice]}")

    #print("Ordenacao C")
    for i in range(8, -1,-1):
        #print(f"Antes C[{i}]: {C[i]}")
        C[i] += C[i+1]
        #print(f"Depois C[{i}]: {C[i]}")

    for i in range(len(dadoskda)-1, -1, -1): #vai puxar de tras para frente e tornar o algoritmo estavel
        linhaDado = dadoskda[i]
        indice = (linhaDado[9] // (10**casaDigitos)) % 10
        B[C[indice] - 1] = linhaDado
        C[indice] -= 1 
    
    return B

def RadixSort(dadoskda, casaDigitos):

    for digitoAtual in range(0, casaDigitos): #1 eh o digito menos significativo, 2 eh o segundo digito menos significativo
        dadoskda = CountingSortDigito(dadoskda, digitoAtual)
    
    return dadoskda #retorna a lista que recebeu de forma atualizada


# Exemplo de uso

#Queremos ordenar por KDA em uma ordenacao em tempo linear

#Saber calcular o KDA
#Calculo do KDA = (Kills + Assists)/Deaths

#Saber fazer uma ordenacao linear

#Implementar essa ideia

if __name__ == "__main__":
    dados = carregar_dados_csv('champs.csv')

    #for linha in dados:
    #    print(linha) #imprime as linhas no formato de um vetor

    for linha in dados:
        kda = int(round(((linha[5] + linha[7]) / linha[6]),3)*1000) #converte os valores decimais para inteiros a fim de usar o radix-sort
        linha.append(kda)
        #print(linha)

    #for linha in dados:
    #   print(linha) #imprime as linhas no formato de um vetor
    dados = RadixSort(dados, 4)

    #for linha in dados:
    #    linha[9] = linha[9] / 1000
    #    print(str(linha[0]) + " " + str(linha[9])) #imprime as linhas no formato de um vetor

    for linha in dados:
        linha[9] = linha[9] / 1000
        print(str(linha[0]) + " " + str(linha[9])) #imprime as linhas no formato de um vetor



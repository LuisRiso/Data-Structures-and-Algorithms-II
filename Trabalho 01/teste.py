receita = input("Nome da receita (ou 'exit' para sair): ")

while receita != "exit":
    dados = []
    print("Digite os ingredientes (pressione ENTER para encerrar):")

    while True:
        nome = input("Nome do ingrediente: ")
        if nome == "":
            break
        quantidade = input("Quantidade: ")
        elemento = {
            "nome": nome,
            "quantidade": quantidade
        }
        dados.append(elemento)

    print(f"\nReceita: {receita}")
    for item in dados:
        print(f"- {item['nome']}: {item['quantidade']}")
    
    print("\n---\n")
    receita = input("Nome da próxima receita (ou 'exit' para sair): ")
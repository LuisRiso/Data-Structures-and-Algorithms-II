#Tabela Hash

#Utiliza uma chave e faz um calculo (funcao de hash) para conseguir 
#um valor que esta entre os numeros de uma tabela

#Ex: 
#Chave 2024001873
#Vetor: lista[200]
#Calculo: 2024001873 % 200 = 73
#Posição: lista[73]

#Problema: pode ter um numero que o resto da divisao sera igual e gera um conflito
#Necessario resolver o conflito

#Solucao 01: mais "simples", inserir o valor para o proximo valor do vetor -> Probing | Sondagem Linear
#Possivel problema: configurou-se as chaves para que tenham um padrão especifico que gerou um problema
#Ex: suas chaves terminam com um valor pequeno por um caracterista da entrada
#Com as chaves parecidas, vai ser formado uma concentracao de chaves na mesma regiao da tabela
#Fara com que você tenha que olhar muitos valores da tabela -> Problema causado pela sondagem linear

#Solucao 02: utilizando uma lista ligada
#Como eh feito?
#Cria a tabela e em cada posicao da tabela ha uma lista ligada com todos os registros que caem nessa mesma posicao
#Ex: duas chaves caem na mesma posicao -> o registro da posicao tera duas chaves e dois valores correspondentes a chave
#Importante: a funcao de hash deve ter um bom espalhamento para que cai-se poucas vezes o mesmo registro 

#Problema da Sondagem Linear
#Pode ser que todas as posicoes da tabela fiquem preenchidas
#Deverah ser feito um realoc para aumentar o tamanho da tabela
#Sugestao: criar um limite que caso esteja, por exemplo, 70% ocupada dobra-se o tamanho
#Problema, necessario realocar todas as chaves para reatribuir as posicoes


#Atentar-se na criacao da funcao hash 
#Muito comum ter viezes na criacao dos registros
#Por exemplo: pode ser que todos os registros fornecam valores pares na funcao
#Isso fara com que somente as posicoes pares da tabela sejam alocadas 
#Sugestao: alocar um numero primo no meu mod (%) para que os valores sejam melhores distribuidos
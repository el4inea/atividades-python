# Lista pré-cadastrada de cidades
cidades = ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba", "Salvador"]

print(f"Cidades disponíveis: {cidades}")
busca = input("\nDigite o nome da cidade que deseja buscar: ")

# Verifica se a cidade está na lista
if busca in cidades:
    posicao = cidades.index(busca)
    print(f"A cidade '{busca}' foi encontrada na posição (índice) {posicao}.")
else:
    print(f"A cidade '{busca}' não está cadastrada na lista.")

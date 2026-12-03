convidados = []

for i in range(3):
    nome = input(f"Digite o nome do {i + 1}º convidado: ")
    convidados.append(nome)

print("Lista atual:", convidados)

desistente = input("Digite o nome do convidado que desistiu: ")
if desistente in convidados:
    convidados.remove(desistente)
else:
    print("Convidado não encontrado na lista.")

print("Lista final de convidados:", convidados)

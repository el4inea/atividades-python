temperaturas = []

for dia in range(1, 8):
    temp = float(input(f"Digite a temperatura do {dia}º dia: "))
    temperaturas.append(temp)

# Inicializando com o primeiro valor da lista para comparação
maxima = temperaturas[0]
minima = temperaturas[0]
soma = 0

for t in temperaturas:
    if t > maxima:
        maxima = t
    if t < minima:
        minima = t
    soma += t

media = soma / len(temperaturas)

print(f"Temperatura máxima: {maxima}°C")
print(f"Temperatura mínima: {minima}°C")
print(f"Média da semana: {media:.2f}°C")

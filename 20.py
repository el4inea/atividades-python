temperaturas = []

print("Informe as temperaturas dos 7 dias da semana:")
for i in range(7):
    temp = float(input(f"Dia {i+1}: "))
    temperaturas.append(temp)

# Inicializa as variáveis com o primeiro elemento da lista
maxima = temperaturas[0]
minima = temperaturas[0]
soma = 0

# Percorre a lista para encontrar máximo, mínimo e somar para a média
for temp in temperaturas:
    if temp > maxima:
        maxima = temp
    if temp < minima:
        minima = temp
    soma += temp

media = soma / len(temperaturas)

print("\n--- Estatísticas da Semana ---")
print(f"Temperatura máxima: {maxima}°C")
print(f"Temperatura mínima: {minima}°C")
print(f"Média da semana: {media:.2f}°C")

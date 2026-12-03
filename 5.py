numeros = []
pares = []

for i in range(10):
    num = int(input(f"Digite o {i + 1}º número inteiro: "))
    numeros.append(num)

for num in numeros:
    if num % 2 == 0:
        pares.append(num)

print("Números digitados:", numeros)
print("Apenas os pares:", pares)

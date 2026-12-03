def filtrar_pares(lista_numeros):
    pares = []
    for num in lista_numeros:
        if num % 2 == 0:
            pares.append(num)
    return pares

print(filtrar_pares([1, 2, 3, 4, 5, 6]))

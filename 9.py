def maior_de_tres(a, b, c):
    maior = a
    if b > maior:
        maior = b
    if c > maior:
        maior = c
    return maior

print("Maior número:", maior_de_tres(a, b, c)

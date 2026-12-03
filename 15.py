mensagem = "Eu sou uma variável GLOBAL"

def demonstrar_escopo():
    
    segredo = "Eu sou uma variável LOCAL"
    print("Dentro da função (lendo global):", mensagem)
    print("Dentro da função (lendo local):", segredo)

demonstrar_escopo()
print("Fora da função (lendo global):", mensagem)

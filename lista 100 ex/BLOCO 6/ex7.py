senha_cadastrada = "senha123"
tentativas_maximas = 3
tentativas_restantes = tentativas_maximas

print("=== SISTEMA DE LOGIN ===")

while tentativas_restantes > 0:
    senha_digitada = input("Digite sua senha: ")

    if senha_digitada == senha_cadastrada:
        print("\nLogin realizado com sucesso! Bem-vindo.")
        break 
    else:
        tentativas_restantes -= 1
        if tentativas_restantes > 0:
            print(f"Senha incorreta! Você ainda tem {tentativas_restantes} tentativa(s).\n")
        else:
            print("\nAcesso bloqueado! Você excedeu o limite de tentativas.")
            
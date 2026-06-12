def decimal_para_binario(numero):
    if numero == 0:
        return "0"
    
    binario = ""
    while numero > 0:
        resto = numero % 2
        binario = str(resto) + binario
        numero = numero // 2
        
    return binario

num = int(input("Digite um número inteiro: "))
print(f"O binário de {num} é: {decimal_para_binario(num)}")
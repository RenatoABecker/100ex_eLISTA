numeros_pares = []

while True:
    entrada = input("Digite um número (ou 'sair' para encerrar): ")
    
    if entrada.lower() == 'sair':
        break
    
    try:
        numero = float(entrada)
        if numero % 2 == 0:
            numeros_pares.append(numero)
    except ValueError:
        print("Por favor, digite um número válido.")

if len(numeros_pares) > 0:
    media = sum(numeros_pares) / len(numeros_pares)
    print(f"A média dos números pares digitados é: {media}")
else:
    print("Nenhum número par foi digitado.")

numero = int(input("Digite um número inteiro positivo: "))
soma_divisores = 0

for i in range(1, numero + 1):
    if numero % i == 0:
        soma_divisores += i

print(f"A soma dos divisores de {numero} é {soma_divisores}")
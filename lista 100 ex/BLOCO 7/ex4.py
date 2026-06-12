lista = []

print("Digite 10 números inteiros:")

for i in range(10):
    n = int(input(f"Número {i + 1}: "))
    if n % 2 == 0:
        lista.append(n)

print("Lista de números pares:", lista)
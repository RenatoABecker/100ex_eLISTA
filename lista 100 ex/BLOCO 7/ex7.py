numeros = []
quadrados = []

print("Digite 7 números:")
for i in range(7):
    num = float(input(f"Número {i + 1}: "))
    numeros.append(num)
    quadrados.append(num ** 2)

print("\nPrimeira lista:", numeros)
print("Segunda lista (quadrados):", quadrados)
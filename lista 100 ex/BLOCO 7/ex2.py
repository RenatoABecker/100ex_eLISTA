numeros = []

for i in range(10):
    n = float(input(f"Digite o {i+1}º número: "))
    numeros.append(n)

soma = sum(numeros)
media = soma / len(numeros)

print(f"\nSoma dos números: {soma}")
print(f"Média dos números: {media}")
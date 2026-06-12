matriz = []
print("Digite os 16 elementos da matriz (linha por linha):")

for i in range(4):
    linha = []
    for j in range(4):
        valor = float(input(f"Elemento [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)

soma_diagonal = 0
for i in range(4):
    soma_diagonal += matriz[i][i]

print("\nMatriz digitada:")
for linha in matriz:
    print(linha)
print(f"\nA soma dos elementos da diagonal principal é: {soma_diagonal}")
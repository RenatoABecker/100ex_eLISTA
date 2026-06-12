matriz = []

print("Digite os elementos da matriz 4x4 (linha por linha):")

for i in range(4):
    linha = []
    valores = input(f"Digite os 4 elementos da linha {i + 1} (separados por espaço): ").split()
    for valor in valores:
        linha.append(int(valor))
    matriz.append(linha)

print("\n--- Resultados ---")
for i in range(4):
    soma_linha = sum(matriz[i])
    print(f"Linha {i + 1}: {matriz[i]} -> Soma: {soma_linha}")
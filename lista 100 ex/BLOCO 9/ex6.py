matriz = []

print("Digite os elementos da matriz 3x3:")
for i in range(3):
    linha = []
    for j in range(3):
        valor = float(input(f"Elemento [{i}][{j}]: "))
        linha.append(valor)
    matriz.append(linha)

maior_valor = matriz[0][0]
linha_maior = 0
coluna_maior = 0

for i in range(3):
    for j in range(3):
        if matriz[i][j] > maior_valor:
            maior_valor = matriz[i][j]
            linha_maior = i
            coluna_maior = j

print("\nMatriz digitada:")
for linha in matriz:
    print(linha)

print(f"\nMaior valor: {maior_valor}")
print(f"Índice do Python (base 0): Linha {linha_maior}, Coluna {coluna_maior}")
print(f"Posição humana (base 1): Linha {linha_maior + 1}, Coluna {coluna_maior + 1}")
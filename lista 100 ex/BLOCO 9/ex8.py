matriz = []
print("Digite os elementos da matriz 3x4 (linha por linha):")

for i in range(3):
    linha = []
    for j in range(4):
        valor = int(input(f"Elemento [linha {i+1}, coluna {j+1}]: "))
        linha.append(valor)
    matriz.append(linha)

print("\n--- Matriz Original (3x4) ---")
for linha in matriz:
    print(linha)

transposta = [[matriz[j][i] for j in range(3)] for i in range(4)]

print("\n--- Matriz Transposta (4x3) ---")
for linha in transposta:
    print(linha)
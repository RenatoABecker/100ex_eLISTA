matriz = []
soma_total = 0

print("Digite os elementos da matriz 3x3 (linha por linha):")

for i in range(3):
    linha = []
    for j in range(3):
        valor = float(input(f"Elemento [ {i} , {j} ]: "))
        linha.append(valor)
        soma_total += valor
    matriz.append(linha)

print("\nMatriz digitada:")
for linha in matriz:
    print(linha)

print(f"\nA soma de todos os elementos da matriz é: {soma_total}")
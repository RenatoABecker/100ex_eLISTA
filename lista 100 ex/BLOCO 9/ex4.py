matriz = []
contador_pares = 0
print("Digite os 9 elementos da matriz 3x3:")

for i in range(3):
    linha = []
    for j in range(3):
        valor = int(input(f"Elemento [ {i} , {j} ]: "))
        linha.append(valor)
        if valor % 2 == 0:
            contador_pares += 1
            
    matriz.append(linha)

print("\nMatriz digitada:")
for linha in matriz:
    print(linha)
print(f"\nQuantidade de elementos pares: {contador_pares}")
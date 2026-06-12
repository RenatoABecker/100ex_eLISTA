def ler_matriz(nome):
    print(f"\nDigite os elementos da Matriz {nome}:")
    matriz = []
    for i in range(2):
        linha = []
        for j in range(2):
            valor = float(input(f"Elemento [{i}][{j}]: "))
            linha.append(valor)
        matriz.append(linha)
    return matriz

matriz_a = ler_matriz("A")
matriz_b = ler_matriz("B")

matriz_soma = []
for i in range(2):
    linha_soma = []
    for j in range(2):
        resultado = matriz_a[i][j] + matriz_b[i][j]
        linha_soma.append(resultado)
    matriz_soma.append(linha_soma)

print("\nMatriz Soma (A + B):")
for linha in matriz_soma:
    print(linha)
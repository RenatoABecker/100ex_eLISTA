def soma_diagonal_principal(matriz):
    n = len(matriz)
    if n > 0:
        assert len(matriz) == len(matriz[0]), "A matriz precisa ser quadrada"
    return sum(matriz[i][i] for i in range(n))

matriz_exemplo = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

resultado = soma_diagonal_principal(matriz_exemplo)
print(f"A soma da diagonal principal é: {resultado}")
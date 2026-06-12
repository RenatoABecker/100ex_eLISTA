def fatorial_iterativo(n):
    if n < 0:
        raise ValueError("O número deve ser um inteiro não negativo.")
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado

print(fatorial_iterativo(5))
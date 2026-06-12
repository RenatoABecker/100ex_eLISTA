def rotacionar_direita(lista):
    if not lista:
        return lista
    return [lista[-1]] + lista[:-1]

numeros = [1, 2, 3, 4, 5]
resultado = rotacionar_direita(numeros)
print(resultado)
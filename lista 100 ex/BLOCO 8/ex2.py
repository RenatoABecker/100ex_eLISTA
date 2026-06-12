def esta_ordenada(lista):
    return all(lista[i] <= lista[i+1] for i in range(len(lista) - 1))

numeros = [1, 2, 3, 4, 5]
print(esta_ordenada(numeros))
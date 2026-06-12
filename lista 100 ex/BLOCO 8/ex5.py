def busca_linear(lista, alvo):
    for i in range(len(lista)):
        if lista[i] == alvo:
            return i
    return -1

numeros = [10, 23, 45, 70, 11, 15]
alvo = 70

resultado = busca_linear(numeros, alvo)
print(f"Posição do elemento: {resultado}")
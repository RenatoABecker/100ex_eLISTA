def calcular_frequencia(lista):
    frequencias = {}
    for numero in lista:
        if numero in frequencias:
            frequencias[numero] += 1
        else:
            frequencias[numero] = 1
    return frequencias

numeros = [10, 20, 10, 30, 20, 10, 40]
resultado = calcular_frequencia(numeros)

print(resultado)
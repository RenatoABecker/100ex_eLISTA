def calcular_media(lista):
    if not lista:
        return 0
    return sum(lista) / len(lista)

numeros = [10, 8.5, 9.0, 7.5, 9]
resultado = calcular_media(numeros)
print(f"A média é: {resultado}")
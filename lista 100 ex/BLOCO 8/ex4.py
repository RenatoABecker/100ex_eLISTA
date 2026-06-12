numeros = [10, -5, 0, 23, -8, 14, -2, 0]

positivos = [n for n in numeros if n > 0]
negativos = [n for n in numeros if n < 0]

print(f"Positivos: {positivos}")
print(f"Negativos: {negativos}")
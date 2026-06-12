def contar_vogais(texto):
    vogais = "aeiou"
    return sum(1 for char in texto.lower() if char in vogais)

frase = "Python é incrível"
print(contar_vogais(frase))
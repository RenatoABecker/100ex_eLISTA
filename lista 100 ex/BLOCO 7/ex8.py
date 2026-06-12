lista1 = [1, 2, 3, 4, 5]
lista2 = [10, 20, 30, 40, 50]

lista_soma = [a + b for a, b in zip(lista1, lista2)]

print(lista_soma)
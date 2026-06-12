lista1 = [10, 20, 30, 40, 50, 20]
lista2 = [30, 40, 50, 60, 70, 30]

elementos_em_comum = list(set(lista1) & set(lista2))
print(elementos_em_comum)
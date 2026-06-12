lista_original = [10, 20, 10, 30, 40, 20, 50, 60, 50, 70]
lista_sem_repeticao = list(dict.fromkeys(lista_original))
print(lista_sem_repeticao)
lista = []

print("Digite 8 números:")
for i in range(8):
    valor = float(input(f"Número {i + 1}: "))
    lista.append(valor)

maior_valor = max(lista)
posicao = lista.index(maior_valor) + 1

print(f"\nO maior valor é {maior_valor} e ele está na posição {posicao}.")
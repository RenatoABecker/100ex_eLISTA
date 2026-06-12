numeros = []

print("Digite 10 números:")
for i in range(10):
    valor = float(input(f"Número {i + 1}: "))
    numeros.append(valor)
busca = float(input("\nDigite o valor que deseja contar: "))
quantidade = numeros.count(busca)
print(f"O número {busca} aparece {quantidade} vez(es) na lista.")
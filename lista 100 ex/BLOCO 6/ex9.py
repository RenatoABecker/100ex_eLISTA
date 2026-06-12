def eh_perfeito(numero):
    if numero <= 0:
        return False
    soma_divisores = 0
    for i in range(1, numero):
        if numero % i == 0:
            soma_divisores += i
            
    return soma_divisores == numero

num = 6
if eh_perfeito(num):
    print(f"{num} é um número perfeito!")
else:
    print(f"{num} não é um número perfeito.")

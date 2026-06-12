def inverter_numero(n):
    invertido = 0
    sinal = -1 if n < 0 else 1
    n = abs(n)
    
    while n > 0:
        ultimo_digito = n % 10
        invertido = (invertido * 10) + ultimo_digito
        n = n // 10
        
    return sinal * invertido

numero = 12345
resultado = inverter_numero(numero)
print(f"Original: {numero}")
print(f"Invertido: {resultado}")
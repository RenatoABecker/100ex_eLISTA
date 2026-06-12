def calcular_total(valores):
    total = 0
    for v in valores:
        total += v
    return total


def calcular_media(valores):
    return calcular_total(valores) / len(valores)


def encontrar_maior(valores, nomes):
    idx = 0
    for i in range(1, len(valores)):
        if valores[i] > valores[idx]:
            idx = i
    return (nomes[idx], valores[idx])


def encontrar_menor(valores, nomes):
    idx = 0
    for i in range(1, len(valores)):
        if valores[i] < valores[idx]:
            idx = i
    return (nomes[idx], valores[idx])


def calcular_percentual(valor, total):
    return round(valor / total * 100, 1)


def formatar_linha(nome, total, media, percentual=None):
    base = f"  {nome:<12}| Total: {total:4} un | Média: {media:5.1f}"
    if percentual is not None:
        return base + f" | {percentual:.1f}%"
    return base
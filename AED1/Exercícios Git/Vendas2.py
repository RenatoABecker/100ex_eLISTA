from utils import (
    calcular_total,
    calcular_media,
    encontrar_maior,
    encontrar_menor,
    calcular_percentual,
    formatar_linha,
)

produtos = ["Produto A", "Produto B", "Produto C", "Produto D"]
dias = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]

vendas = [
    [45, 38, 52, 41, 60, 55, 21],
    [30, 42, 35, 48, 39, 55, 29],
    [28, 35, 40, 33, 45, 38, 22],
    [46, 47, 35, 40, 27, 53, 23],
]

totais_produto = [calcular_total(vendas[i]) for i in range(len(produtos))]
medias_produto = [calcular_media(vendas[i]) for i in range(len(produtos))]

totais_dia = [calcular_total([vendas[i][j] for i in range(len(produtos))]) for j in range(len(dias))]
medias_dia = [calcular_media([vendas[i][j] for i in range(len(produtos))]) for j in range(len(dias))]

total_geral = calcular_total(totais_produto)

print("===== RELATÓRIO DE VENDAS — SEMANA =====\n")

print("--- Por produto ---")
for i in range(len(produtos)):
    perc = calcular_percentual(totais_produto[i], total_geral)
    print(formatar_linha(produtos[i], totais_produto[i], medias_produto[i], perc))

print("\n--- Por dia ---")
for j in range(len(dias)):
    print(formatar_linha(dias[j], totais_dia[j], medias_dia[j]))

print("\n-----------------------------------------")
mp_nome, mp_val = encontrar_maior(totais_produto, produtos)
pp_nome, pp_val = encontrar_menor(totais_produto, produtos)
md_nome, md_val = encontrar_maior(totais_dia, dias)
pd_nome, pd_val = encontrar_menor(totais_dia, dias)

print(f"  Melhor produto : {mp_nome} ({mp_val} un)")
print(f"  Pior produto   : {pp_nome} ({pp_val} un)")
print(f"  Melhor dia     : {md_nome} ({md_val} un)")
print(f"  Pior dia       : {pd_nome} ({pd_val} un)")
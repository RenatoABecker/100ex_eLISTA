cidade = [
    [1, 0, 2, 0, 1],
    [0, 9, 2, 1, 3],
    [1, 0, 1, 9, 2],
    [9, 3, 0, 2, 1],
    [0, 1, 2, 0, 9]
]

# ─── Missão 1 ───────────────────
print("=== MAPA DE MatrixCity ===")
for i in range(len(cidade)):
    for j in range(len(cidade[i])):
        print(cidade[i][j], end=" ")
    print()

casas = hospitais = geradores = destruidas = 0
for i in range(len(cidade)):
    for j in range(len(cidade[i])):
        if cidade[i][j] == 1:
            casas += 1
        elif cidade[i][j] == 2:
            hospitais += 1
        elif cidade[i][j] == 3:
            geradores += 1
        elif cidade[i][j] == 9:
            destruidas += 1

print("=== RELATÓRIO ===")
print(f"Casas: {casas}  |  Hospitais: {hospitais}  |  Geradores: {geradores}  |  Áreas destruídas: {destruidas}")

# ─── Missão 2 ──────────────────────
print("\n=== HOSPITAIS EM PERIGO ===")
for i in range(len(cidade)):
    for j in range(len(cidade[i])):
        if cidade[i][j] == 2:
            em_perigo = False
            if i > 0 and cidade[i-1][j] == 9:
                em_perigo = True
            if i < len(cidade) - 1 and cidade[i+1][j] == 9:
                em_perigo = True
            if j > 0 and cidade[i][j-1] == 9:
                em_perigo = True
            if j < len(cidade[i]) - 1 and cidade[i][j+1] == 9:
                em_perigo = True
            if em_perigo:
                print(f"Hospital em ({i},{j}): EM PERIGO! Vizinho destruído detectado.")
            else:
                print(f"Hospital em ({i},{j}): SEGURO")

# ─── Missão 3 ─────────────────────────
print("\n=== ALCANCE DOS GERADORES ===")
total_com_energia = 0
for i in range(len(cidade)):
    tem_gerador = False
    for j in range(len(cidade[i])):
        if cidade[i][j] == 3:
            tem_gerador = True
            break
    if tem_gerador:
        hospitais_linha = []
        for j in range(len(cidade[i])):
            if cidade[i][j] == 2:
                hospitais_linha.append((i, j))
        total_com_energia += len(hospitais_linha)
        if hospitais_linha:
            print(f"Gerador na linha {i} → Hospitais atendidos nessa linha: {', '.join(str(h) for h in hospitais_linha)}")
        else:
            print(f"Gerador na linha {i} → Hospitais atendidos nessa linha: nenhum")

print(f"Total de hospitais com energia: {total_com_energia}")

# ─── Missão 4 ──────────────────────
print("\n=== ROTAS DE EVACUAÇÃO ===")
for i in range(len(cidade)):
    segura = True
    for j in range(len(cidade[i])):
        if cidade[i][j] == 9:
            segura = False
            break
    if segura:
        print(f"Linha {i}: SEGURA ✓")
    else:
        print(f"Linha {i}: BLOQUEADA ✗")
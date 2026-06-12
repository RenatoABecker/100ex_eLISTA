from utils import (
    imprimir_arvore,
    buscar_personagem,
    calcular_geracao,
    contar_descendentes,
    listar_nomes,
    maior_idade,
)

familia = {
    "nome": "Aldo", "idade": 80, "filhos": [
        {"nome": "Beatriz", "idade": 55, "filhos": [
            {"nome": "Daniel", "idade": 30, "filhos": []},
            {"nome": "Elisa",  "idade": 27, "filhos": [
                {"nome": "Hugo", "idade": 5, "filhos": []}
            ]}
        ]},
        {"nome": "Carlos", "idade": 52, "filhos": [
            {"nome": "Fernanda", "idade": 25, "filhos": []},
            {"nome": "Gabriel",  "idade": 22, "filhos": []}
        ]},
        {"nome": "Diana", "idade": 48, "filhos": [
            {"nome": "Isabela", "idade": 20, "filhos": []}
        ]}
    ]
}

print("===== ÁRVORE GENEALÓGICA =====\n")
imprimir_arvore(familia)
print("\n==============================\n")

nome_buscado = input("Digite o nome do personagem: ")
personagem = buscar_personagem(familia, nome_buscado)

if personagem:
    geracao     = calcular_geracao(familia, nome_buscado)
    descendentes = contar_descendentes(personagem)
    print(f"\nPersonagem encontrado:")
    print(f"  Nome        : {personagem['nome']}")
    print(f"  Idade       : {personagem['idade']} anos")
    print(f"  Geração     : {geracao}")
    print(f"  Descendentes: {descendentes}")
else:
    print(f"\nPersonagem '{nome_buscado}' não encontrado na árvore.")

nomes = listar_nomes(familia)
print(f"\nTodos os membros: {', '.join(nomes)}")

print(f"\nTotal de membros   : {len(nomes)}")

velho = maior_idade(familia)
print(f"Membro mais velho  : {velho['nome']} ({velho['idade']} anos)")

print(f"Descendentes de {familia['nome']}: {contar_descendentes(familia)}")
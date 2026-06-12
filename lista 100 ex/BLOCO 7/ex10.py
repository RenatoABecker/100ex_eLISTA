def alunos_acima_da_media(notas):
    if not notas:
        return 0
    
    media = sum(notas) / len(notas)
    acima_da_media = [nota for nota in notas if nota > media]
    
    return len(acima_da_media), media

notas_alunos = [7.5, 8.0, 6.0, 9.5, 5.5, 7.0]
quantidade, media_turma = alunos_acima_da_media(notas_alunos)

print(f"Média da turma: {media_turma:.2f}")
print(f"Alunos acima da média: {quantidade}")
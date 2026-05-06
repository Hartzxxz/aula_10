# calcule a media de notas
# Nao sabemos quantos alunos, mas todos teram 4 notas sempre
def calcula_media(lista_notas):
    tot = sum(lista_notas)
    media = tot / len(lista_notas)

contador = 1 

#resposta = 'S'
while True:
    print(f'Aluno {contador}')
    aluno = input("Nome do Aluno")

    notas = []    
    try:
        for i in range(4):
            nota = float(input('informe a nota: '))
            notas.append(nota)

    
    
    except ValueError:
        print('Erro: Informe apenas valores validos!!: ')
    else:
        total, media = calcula_media(notas)    
    
        print("\nresultado:")
        print(f"Aluno: {aluno}")
        print(f"total da nota: {total}")
        print(f'media: {media:.2f}')
    finally:
        print('Processo encerrado para o aluno.')
    
    
    
    opcao = input('Deseja calcular a nota para outro aluno? ').strip().upper()
    if opcao != 'S':
        break
contador != 1 
print('\n Programa encerrado')

#for i in range(5):
   # total_produzido = float(input('valor total de Vendas: '))
    #funcionario = int(input('Total de Funcionarios:'))

    #media_por_funcionario = total_produzido / funcionario
    #print(f'Media por funcionario: {media_por_funcionario:.2f}')

# for com try. Nao para de executar, se lança um erro
for i in range(5):
    try:
        total_produzido = float(input('valor total de Vendas: '))
        funcionario = int(input('Total de Funcionarios:'))

        media_por_funcionario = total_produzido / funcionario
        print(f'Media por funcionario: {media_por_funcionario:.2f}')
    except ValueError:
        print('informe um numero')
    except ZeroDivisionError:
        print('Funcionario nao pode ser zero!!')
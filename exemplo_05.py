print('--- calculo de Produtividade ---')

try:
    total_produzido = float(input('valor total de Vendas: '))
    funcionario = int(input('Total de Funcionarios:'))
    media_por_funcionario = total_produzido / funcionario
    
except Exception as e:
    print(f'ops! erro nos valores de entrada {e}')
except KeyboardInterrupt:
    print('Operaçao cancelada pelo usuario')
# se nao der erro executar else
else:
    print(f'Media por funcionario: {media_por_funcionario:.2f}')
finally: 
#executado com erro ou nao o finally sempre vai executar.
    print('Programa encerrado.')
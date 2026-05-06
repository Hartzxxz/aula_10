saldo = 1000

print(' == Caixa Eletronico 24HRS ==')
print(f'Saldo atual da conta: {saldo}')

try:
    valor = float(input('Digite o valor que deseja sacar: '))

    if valor <= 0:
        print('Valor inválido! Digite um número maior que zero.')
    elif valor > saldo:
        print('Saldo insuficiente para realizar o saque.')
    else:
        saldo -= valor
        print(f'Saque de R${valor:.2f} realizado com sucesso!')
        print(f'Saldo restante: R${saldo:.2f}')

except ValueError:
    print('Erro: você deve digitar um número válido!')
except KeyboardInterrupt:
    print('Operaçao cancelada pelo usuario')
finally:
    print('Programa encerrado.')
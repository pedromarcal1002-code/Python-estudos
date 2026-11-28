nome = input('Nome de usuário: ')
senha = input('Senha: ')
saldo = 1000.00
senha_valida = '10022004'

if len(senha) >= 4 and senha == senha_valida and len(senha) == len(senha_valida):
    print('Acesso permitido')
    print('Menu:')
    print('1-Saldo')
    print('2-Depósito')
    print('3-Saque')
    opcao = input('Escolha uma opção: ')
    if opcao == '1':
       print(f'Saldo: {saldo:.2f}')
    elif opcao == '2':
       print('Depósito')
       depositar = float(input('Valor do depósito: '))
       novo_saldo = saldo + depositar
       print(f'Novo saldo: {novo_saldo:.2f}')
    elif opcao == '3':
       print('Saque')
       sacar = float(input('Valor a sacar: '))
       novo_saldo_saque = saldo - sacar
       print(f'saldo atualizado: {novo_saldo_saque:.2f}')
    else:
       print('Opção invalida')

else:
    print('Senha invalida')



  

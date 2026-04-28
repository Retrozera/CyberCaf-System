from computadores import Computadores
from historico import mostrar_historico

# Computadores criados (objetos5)
Computadores('PC Gamer', 1)
Computadores('PC Gamer', 2)
Computadores('PC Gamer', 3)

def mostrar_menu():
    print('\n=== CYBER CAFÉ ===')
    print('1 - Listar computadores')
    print('2 - Iniciar sessão')
    print('3 - Encerrar sessão')
    print('4 - Ver histórico')
    print('5 - Sair')

while True:
    mostrar_menu()
    opcao = input('Escolha: ')

    if opcao == '1':
        Computadores.listar_computadores()

    elif opcao == '2':
        nome = input('Nome do cliente: ')

        try:
            numero = int(input('Número do PC: '))
        except ValueError:
            print('Digite um número válido.')
            continue

        pc = Computadores.buscar_pc(numero)

        if pc:
            if pc._status:
                print('Esse computador já está em uso.')
            else:
                pc.iniciar_sessao(nome)
        else:
            print('Computador não encontrado.')

    elif opcao == '3':
        try:
            numero = int(input('Número do PC: '))
        except ValueError:
            print('Digite um número válido.')
            continue

        pc = Computadores.buscar_pc(numero)

        if pc:
            if not pc._status:
                print('Esse computador já está livre.')
            else:
                pc.encerrar_sessao()
        else:
            print('Computador não encontrado.')

    elif opcao == '4':
        mostrar_historico()

    elif opcao == '5':
        print('Saindo...')
        break

    else:
        print('Opção inválida.')

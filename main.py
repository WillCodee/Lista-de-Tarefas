print("              LISTAS DE TAREFAS                \n",)

op=0

while op != 5:
    print('\n1 - Criar uma Nova Tarefa ',end='')
    print('\n2 - Editar uma Tarefa Existente',end='')
    print('\n3 - Excluir uma Tarefa ',end='')
    print('\n4 - Marcar uma tarefa como "Concluído" ',end='')
    print('\n5 - Sair ',end='')

    op = int(input('\nInforme a Operação que deseja Realizar: '))

    if op  == 1:
        #Criar uma Nova Tarefa
        print('1')
    
    elif op == 2:
        #Editar uma Tarefa Existente
        print('2')
    elif op == 3:
        #Excluir uma Tarefa
        print('3')
    elif op == 4:
        #Marcar uma Tarefa como Concluido
        print('4')
    else:
        #Saindo do Programa
        print('\n Saindo da Lista de Tarefas...')
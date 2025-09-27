from os import system #Modulo pra apagar a tela

tarefas = {}
id = 0


def create_task(task):
    global id
    id += 1
    tarefas[id] = (task, 'Em Andamento')

def update_task(update_id):
    if update_id in tarefas:
        new_task = input('Digite a Nova Descrição da Tarefa: ')
        tarefas[update_id] = (new_task, status)
        print('Tarefa Atualizada com Sucesso!')
    else:
        print('Tarefa não encontrada.')


def exclude_task(erase_id):
    if erase_id in tarefas:
        del tarefas[erase_id]
        print('Tarefa deletada com Sucesso!')
    else:
        print('Tarefa não encontrada')

def changeStatus(change_id):
    if change_id in tarefas:
        tarefas[change_id] = (tarefa, 'Concluido')
        print('Tarefa Concluida')
    else:
        print('Tarefa não Encontrada')

def displayTasks():
    global status
    for id in tarefas:
        tarefa, status = tarefas[id]
        print(f'ID:{id} | {tarefa} | Status: {status}')

#///////////////PAINEL DE TAREFAS///////////////////////


try:
    op=0
    while op != 5:
        print("\n\n              LISTAS DE TAREFAS                \n",)
        
        displayTasks()

        print('\nEscolha uma das Opções Abaixo: ',end='')
        print('\n1 - Criar uma Nova Tarefa ',end='')
        print('\n2 - Editar uma Tarefa Existente',end='')
        print('\n3 - Excluir uma Tarefa ',end='')
        print('\n4 - Marcar uma tarefa como "Concluído" ',end='')
        print('\n5 - Sair ',end='')

        op = int(input('\nInforme a Operação que deseja Realizar: '))

        system('cls') #apagar a Tela

        if op  == 1:
            #Criar uma Nova Tarefa
            print("              Criando uma Nova Tarefa               \n",)
            tarefa = input('Digite a Tarefa que deseja Adicionar: ')
            create_task(tarefa)
            print("Tarefa Adicionada com Sucesso!")
            Enter = input("Pressione Enter para continuar...")

            system('cls') #apagar a Tela
        
        elif op == 2:
            #Editar uma Tarefa Existente
            print("              Editando uma Tarefa               \n",)

            displayTasks()

            try:
                EditforId = int(input('\n\nDigite o ID da Tarefa que deseja Editar: '))
                update_task(EditforId)        
                Enter = input("Pressione Enter para continuar...")
                system('cls') #apagar a Tela
            except ValueError:
                print("Valor Informado está Incorreto")
                Enter = input("Pressione Enter para continuar...")
                system('cls') #apagar a Tela



        elif op == 3:
            #Excluir uma Tarefa
            print("              Excluindo uma Tarefa               \n",)
            displayTasks()

            try:
                ExcludeforId = int(input('\n\nDigite o ID da Tarefa que deseja Deletar: '))
                exclude_task(ExcludeforId)
                Enter = input("Pressione Enter para continuar...")
                system('cls') #apagar a Tela
            except ValueError:
                print("Valor Informado está Incorreto")
                Enter = input("Pressione Enter para continuar...")
                system('cls') #apagar a Tela


        elif op == 4:
            #Marcar uma Tarefa como Concluido
            print("              Marcando uma Tarefa Concluida            \n",)
            displayTasks()

            try:
                change_statusForId = int(input('\n\nDigite o ID da Tarefa Concluida: '))
                changeStatus(change_statusForId)
                Enter = input("Pressione Enter para continuar...")
                system('cls') #apagar a Tela
            except ValueError:
                print("Valor Informado está Incorreto")
                Enter = input("Pressione Enter para continuar...")
                system('cls') #apagar a Tela

        elif op == 5:
            #Saindo do Programa
            print('\n Saindo da Lista de Tarefas...')
        else:
            #Caso não seja nenhum dos valores
            system('cls') #apagar a Tela
            print('\n Operação Incorreta!')
            Enter = input("Pressione Enter para voltar ao Menu de Opções...")
            system('cls') #apagar a Tela
    
except ValueError:
    print("Valor Informado está Incorreto")
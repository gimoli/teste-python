tarefas = []

while True:
    print("\n1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a tarefa: ")
        tarefas.append(tarefa)

    elif opcao == "2":
        for i, t in enumerate(tarefas):
            print(i, "-", t)

    elif opcao == "3":
        numero = int(input("Digite o número da tarefa: "))
        tarefas.pop(numero)

    elif opcao == "4":
        break

    else:
        print("Opção inválida")
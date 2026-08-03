"""
Projeto: Lista de Tarefas no Terminal
Demonstra os 4 pilares da lógica de programação:
- Sequência: o programa roda passo a passo
- Variáveis: 'tarefas' guarda a lista, 'opcao' guarda a escolha do usuário
- Repetição: o menu fica em loop até o usuário sair
- Condição: cada opção do menu é tratada com if/elif
"""

tarefas = []

def mostrar_menu():
    print("\n===== LISTA DE TAREFAS =====")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Marcar tarefa como concluída")
    print("4 - Remover tarefa")
    print("5 - Sair")

def listar_tarefas():
    if not tarefas:
        print("\nNenhuma tarefa cadastrada.")
        return
    print("\nSuas tarefas:")
    for i, tarefa in enumerate(tarefas):
        status = "✔" if tarefa["concluida"] else " "
        print(f"[{status}] {i + 1} - {tarefa['descricao']}")

def adicionar_tarefa():
    descricao = input("Digite a nova tarefa: ")
    tarefas.append({"descricao": descricao, "concluida": False})
    print("Tarefa adicionada!")

def concluir_tarefa():
    listar_tarefas()
    if not tarefas:
        return
    try:
        numero = int(input("Número da tarefa concluída: ")) - 1
        if 0 <= numero < len(tarefas):
            tarefas[numero]["concluida"] = True
            print("Tarefa marcada como concluída!")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite um número válido.")

def remover_tarefa():
    listar_tarefas()
    if not tarefas:
        return
    try:
        numero = int(input("Número da tarefa a remover: ")) - 1
        if 0 <= numero < len(tarefas):
            removida = tarefas.pop(numero)
            print(f"Tarefa '{removida['descricao']}' removida.")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite um número válido.")

# Loop principal do programa (repetição)
while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_tarefa()
    elif opcao == "2":
        listar_tarefas()
    elif opcao == "3":
        concluir_tarefa()
    elif opcao == "4":
        remover_tarefa()
    elif opcao == "5":
        print("Até logo!")
        break
    else:
        print("Opção inválida, tente novamente.")

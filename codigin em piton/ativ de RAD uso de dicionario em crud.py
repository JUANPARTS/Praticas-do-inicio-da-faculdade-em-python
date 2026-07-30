funcionarios = []  # Lista para armazenar os funcionários


def add_funcionario():  # função para adicionar funcionários e seus dados
    nome = input("Digite o nome do funcionario: ")
    cargo = input("Digite o cargo: ")
    salario = float(input("Digite o salario: "))

    funcionario = {
        'nome': nome,
        'cargo': cargo,
        'salario': salario
    }

    funcionarios.append(funcionario)
    print("Funcionario adicionado com sucesso!")


def listar_funcionario():  # função para listar funcionários adicionados
    if not funcionarios:  # verificador pra saber se tem funcionários registrados ou nao
        print("Não há funcionarios cadastrados.")
        return

    print("-" * 40)  # linha de separação
    print("Lista de funcionarios:")
    print("-" * 40)  # linha de separação

    for funcionario in funcionarios:
        print(f"Nome: {funcionario['nome']}, Cargo: {funcionario['cargo']}, Salário: R$ {funcionario['salario']:.2f}")
        print("-" * 40)  # linha de separação


def atualizar_funcionario():  # função para atualizar funcionário
    if not funcionarios:
        print("Não há funcionarios cadastrados.")
        return

    nome = input("Digite o nome do funcionario que deseja atualizar: ")

    for funcionario in funcionarios:
        if funcionario['nome'].lower() == nome.lower():
            print("-" * 40)  # linha de separação
            print(
                f"Dados do funcionario: Nome: {funcionario['nome']}, Cargo: {funcionario['cargo']}, Salário: R$ {funcionario['salario']:.2f}")
            print("-" * 40)  # linha de separação

            novo_nome = input("Digite o novo nome (ou pressione Enter para manter o atual): ")
            novo_cargo = input("Digite o novo cargo (ou pressione Enter para manter o atual): ")
            novo_salario = input("Digite o novo salario (ou pressione Enter para manter o atual): ")

            if novo_nome:
                funcionario['nome'] = novo_nome

            if novo_cargo:
                funcionario['cargo'] = novo_cargo

            if novo_salario:
                funcionario['salario'] = float(novo_salario)

            print("Funcionario atualizado com sucesso!")
            return

    print("Funcionario não encontrado.")


def excluir_todos_funcionarios():  # função de exclusão geral
    if not funcionarios:
        print("Não há funcionarios para excluir.")
        return

    confirmacao = input("Tem certeza que deseja excluir TODOS os funcionarios? (s/n): ")
    if confirmacao.lower() == 's':
        funcionarios.clear()
        print("Todos os funcionarios foram excluídos com sucesso!")
    else:
        print("Operação cancelada.")


def menu():  # função do menu
    print("-" * 40)  # linha de separação
    print("C A D A S T R O   D O S   F U N C I O N A R I O S")
    print("-" * 40)  # linha de separação
    print("1) INSERIR FUNCIONARIO")
    print("2) EXIBIR TODOS OS FUNCIONARIOS")
    print("3) ATUALIZAR FUNCIONARIO")
    print("4) EXCLUIR TODOS OS FUNCIONARIOS")
    print("5) SAIR")
    print("-" * 40)  # linha de separação


# Estrutura principal do programa
while True:  # estrutura de repetição do menu
    menu()  # chamando função menu
    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        add_funcionario()  # chamando a respectiva função
    elif escolha == "2":
        listar_funcionario()  # chamando a respectiva função
    elif escolha == "3":
        atualizar_funcionario()  # Chamando a respectiva função
    elif escolha == "4":
        excluir_todos_funcionarios()  # chamando a respectiva função
    elif escolha == "5":  # método de interromper o código
        print("Saindo do programa...")
        break
    else:  # jeito de guiar o usuário para usar apenas as opções existentes
        print("Opção inválida. Por favor, escolha uma opção válida.")
# ALUNOS:JUAN PABLO ALVES DA SILVA;KAIKE SANT'ANA COELHO
# ALUNOS:JUAN PABLO ALVES DA SILVA;KAIKE SANT'ANA COELHO

class Aluno:
    def __init__(self, nome, matricula, nota1, nota2):
        self.nome = nome
        self.matricula = matricula
        self.nota1 = nota1
        self.nota2 = nota2
    def calcular_media(self):#funçao para calcular media
        return (self.nota1 + self.nota2) / 2

alunos = []#indice usando para guiar alguns recursos

def menu():#funçao do menu
  print("-" * 15)#linha de separaçao
  print("C A D A S T R O   D O S   A L U N O S")
  print("-" * 15)#linha de separaçao
  print("1) INSERIR")
  print("2) EXIBIR TODOS OS ALUNOS")
  print("3) PESQUISA ALUNO PELA MATRICULA")
  print("4) ATUALIZAR ALUNO")
  print("5) EXCLUIR PELO NÚMERO DA MATRICULA")
  print("6) EXCLUIR TODOS OS ALUNOS")
  print("7) SAIR")
  print("-" * 15)#linha de separaçao

def add_alunos():#funçao para adicionar alunos e seus dados
  nome = input("Digite o nome do aluno: ")
  matricula = int(input("Digite a matrícula do aluno: "))
  # Validação da matrícula
  if any(aluno.matricula == matricula for aluno in alunos):#any está procurando valores iguais dentro da variável
    print("Matrícula já existe! Digite outra matrícula.")
    return
  nota1 = float(input("Digite a nota 1: "))
  nota2 = float(input("Digite a nota 2: "))

  if nota1 > 10 or nota2 > 10:# Validação das notas
    print("As notas devem ser menores que 10. Tente novamente.")
    return
  aluno = Aluno(nome, matricula, nota1, nota2)
  alunos.append(aluno)
  print("Aluno adicionado com sucesso!")


def listar_alunos():#funçao para listar alunos adicionados
  if not alunos:#verificador pra saber se tem alunos registrados ou nao
    print("Não há alunos cadastrados.")
    return
  print("-" * 15)#linha de separaçao
  print("Lista de Alunos:")
  print("-" * 15)#linha de separaçao
  for aluno in alunos:
    media = aluno.calcular_media()
    print(f"Nome:{aluno.nome},Matrícula:{aluno.matricula},Nota 1:{aluno.nota1},Nota 2:{aluno.nota2},Média:{media:.2f}")
  print("-" * 15)#linha de separaçao

def pesquisar_aluno():#funçao de pesquisa de aluno usando matricula
  matricula = int(input("Digite a matrícula do aluno: "))
  for aluno in alunos:#for que verifica se tem alunos registrados ou nao e printa
    if aluno.matricula == matricula:
      media = aluno.calcular_media()
      print("-" * 15)#linha de separaçao
      print(f"Nome: {aluno.nome}, Matrícula: {aluno.matricula}, Nota 1: {aluno.nota1}, Nota 2: {aluno.nota2},Média:{media:.2f}")
      print("-" * 15)#linha de separaçao
      return
  print("Aluno não encontrado.")

def atualizar_aluno():# funçao para atualizar aluno
  matricula = int(input("Digite a matrícula do aluno que deseja atualizar: "))
  for i, aluno in enumerate(alunos):
    if aluno.matricula == matricula:
      print("-" * 15)#linha de separaçao
      print(f"Dados do aluno: Nome: {aluno.nome}, Matrícula: {aluno.matricula}, Nota 1: {aluno.nota1}, Nota 2: {aluno.nota2}")
      print("-" * 15)#linha de separaçao

      novo_nome = input("Digite o novo nome (ou pressione Enter para manter o atual): ")
      if novo_nome:
        aluno.nome = novo_nome

      nova_nota1 = input("Digite a nova nota 1 (ou pressione Enter para manter a atual): ")
      if nova_nota1:
        aluno.nota1 = float(nova_nota1)

      nova_nota2 = input("Digite a nova nota 2 (ou pressione Enter para manter a atual): ")
      if nova_nota2:
        aluno.nota2 = float(nova_nota2)

      print("Aluno atualizado com sucesso!")
      return

  print("Aluno não encontrado.")

def excluir_aluno():#funçao de exclusao usando matricula
  matricula = int(input("Digite a matrícula do aluno: "))
  for i, aluno in enumerate(alunos):#jeito de puxar o indice criado la em cima
    if aluno.matricula == matricula:
      del alunos[i]# Se a matrícula existir, o aluno é removido da lista alunos usando del com o índice i.
      print("Aluno excluído com sucesso!")
      return
  print("Aluno não encontrado.")

def excluir_tdsaluno():#funçao de exclusao geral
  alunos.clear()
  print("Todos os alunos foram excluídos com sucesso!")

while True:#estrutura de repetiçao do menu
  menu()#chamando funçao menu
  escolha = input("Escolha uma opção: ")

  if escolha == "1":
    add_alunos()#chamando a respectiva funçao
  elif escolha == "2":
    listar_alunos()#chamando a respectiva funçao
  elif escolha == "3":
    pesquisar_aluno()#chamando a respectiva funçao
  elif escolha == "4":
    atualizar_aluno() # Chamando a respectiva função
  elif escolha == "5":
    excluir_aluno()#chamando a respectiva funçao
  elif escolha == "6":
    excluir_tdsaluno()#chamando a respectiva funçao
  elif escolha == "7":#metodo de interromper o codigo
    print("Saindo do programa...")
    break
  else:#jeito de guiar o usuario para usar apenas as opçoes existentes
    print("Opção inválida. Por favor, escolha uma opção válida.")

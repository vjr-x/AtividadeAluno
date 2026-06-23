from modelos import Aluno, listar_alunos

def exibir_menu():
    print("\n===========================")
    print("Diário de Classe")
    print("0 - Sair")
    print("1 - Cadastrar Aluno")
    print("2 - Guardar Notas")
    print("===========================")

def cadastrar():
    nome = input("Digite o nome: ")
    media = float(input("Digite a nota: "))

    aluno = Aluno(nome, media)
    aluno.salvar()

def mostrar():
    for aluno in listar_alunos():
        aluno.exibir()

while True:
    opcao = input("Digite uma opção: ")

    
    if opcao == "0":
        break

    elif opcao == "1":
        cadastrar()

    elif opcao == "2":
        mostrar()

    else:
        print("Opção Inválida! Tente novamente")

from cadastro import cadastrar_aluno
from consulta import listar_alunos, consultar_aluno
from remocao import remover_aluno

def exibir_menu():
    print("\n===== SISTEMA DE CADASTRO =====")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Consultar aluno")
    print("4 - Remover aluno")
    print("5 - Sair")


def main():
    alunos = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_aluno(alunos)

        elif opcao == "2":
            listar_alunos(alunos)

        elif opcao == "3":
            consultar_aluno(alunos)

        elif opcao == "4":
            remover_aluno(alunos)

        elif opcao == "5":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
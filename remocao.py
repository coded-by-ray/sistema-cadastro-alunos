def remover_aluno(alunos):
    print("\n===== REMOÇÃO DE ALUNO =====")

    if not alunos:
        print("Nenhum aluno cadastrado!")
        return

    matricula = input("Informe a matrícula: ").strip()

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print(f"Aluno encontrado: {aluno['nome']}")

            confirmacao = input("Deseja remover? (S/N): ").upper().strip()

            if confirmacao == "S":
                alunos.remove(aluno)
                print("Aluno removido com sucesso!")
            else:
                print("Remoção cancelada!")

            return

    print("Aluno não encontrado!")
def listar_alunos(alunos):
    print("\n===== LISTA DE ALUNOS =====")

    if not alunos:
        print("Nenhum aluno cadastrado!")
        return

    for aluno in alunos:
        print(f"\nNome: {aluno['nome']}")
        print(f"Matrícula: {aluno['matricula']}")
        print(f"Idade: {aluno['idade']}")
        print(f"Turma: {aluno['turma']}")
        print("-" * 30)

    print(f"Total de alunos: {len(alunos)}")

def consultar_aluno(alunos):
    print("\n===== CONSULTA DE ALUNO =====")

    if not alunos:
        print("Nenhum aluno cadastrado!")
        return

    matricula = input("Informe a matrícula: ").strip()

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print("\nAluno encontrado!")
            print(f"Nome: {aluno['nome']}")
            print(f"Matrícula: {aluno['matricula']}")
            print(f"Idade: {aluno['idade']}")
            print(f"Turma: {aluno['turma']}")
            return

    print("Aluno não encontrado!")
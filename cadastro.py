def cadastrar_aluno(alunos):
    print("\n===== CADASTRO DE ALUNO =====")

    nome = input("Nome completo: ").strip()
    matricula = input("Matrícula: ").strip()
    idade = input("Idade: ").strip()
    turma = input("Turma: ").strip()

    if not nome or not matricula or not idade or not turma:
        print("Todos os campos devem ser preenchidos!")
        return

    if not idade.isdigit() or int(idade) <= 0:
        print("Idade inválida!")
        return

    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print("Matrícula já cadastrada!")
            return

    aluno = {
        "nome": nome,
        "matricula": matricula,
        "idade": int(idade),
        "turma": turma
    }

    alunos.append(aluno)

    print("Aluno cadastrado com sucesso!")
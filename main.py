# === SISTEMA CLÍNICA VIDA+ ===

# Lista que vai armazenar todos os pacientes
pacientes = []

def cadastrar_paciente():
    print("\n=== CADASTRAR PACIENTE ===")
    nome = input("Nome do paciente: ").strip()
    idade = int(input("Idade: "))
    telefone = input("Telefone: ").strip()

    paciente = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }

    pacientes.append(paciente)
    print("Paciente cadastrado com sucesso!\n")


def ver_estatisticas():
    print("\n=== ESTATÍSTICAS ===")

    if len(pacientes) == 0:
        print("Nenhum paciente cadastrado.\n")
        return

    total = len(pacientes)
    media_idade = sum(p["idade"] for p in pacientes) / total
    mais_novo = min(pacientes, key=lambda x: x["idade"])
    mais_velho = max(pacientes, key=lambda x: x["idade"])

    print(f"Total de pacientes: {total}")
    print(f"Idade média: {media_idade:.2f}")
    print(f"Paciente mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)\n")


def buscar_paciente():
    print("\n=== BUSCAR PACIENTE ===")
    nome_busca = input("Digite o nome: ").strip().lower()

    encontrados = [p for p in pacientes if p["nome"].lower() == nome_busca]

    if encontrados:
        for p in encontrados:
            print(f"Nome: {p['nome']} | Idade: {p['idade']} | Telefone: {p['telefone']}")
    else:
        print("Paciente não encontrado.")

    print()


def listar_pacientes():
    print("\n=== LISTA DE PACIENTES ===")

    if len(pacientes) == 0:
        print("Nenhum paciente cadastrado.\n")
        return

    for p in pacientes:
        print(f"Nome: {p['nome']} | Idade: {p['idade']} | Telefone: {p['telefone']}")

    print()


def menu():
    while True:
        print("=== SISTEMA CLÍNICA VIDA+ ===")
        print("1. Cadastrar paciente")
        print("2. Ver estatísticas")
        print("3. Buscar paciente")
        print("4. Listar todos os pacientes")
        print("5. Sair")

        opc = input("Escolha uma opção: ")

        if opc == "1":
            cadastrar_paciente()
        elif opc == "2":
            ver_estatisticas()
        elif opc == "3":
            buscar_paciente()
        elif opc == "4":
            listar_pacientes()
        elif opc == "5":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida! Tente novamente.\n")


menu()
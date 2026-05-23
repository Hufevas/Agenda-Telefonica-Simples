from datetime import datetime

from contato import Contato
from contato_emergencia import ContatoEmergencia
from evento import Evento
from agenda import Agenda


def ler_data(mensagem):
    while True:
        try:
            data_str = input(mensagem)
            return datetime.strptime(data_str, "%d/%m/%Y").date()

        except ValueError:
            print("Data inválida! Use o formato dd/mm/aaaa.")


def criar_contato():
    try:
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        datanasc = ler_data("Data de nascimento (dd/mm/aaaa): ")
        email = input("E-mail: ")

        contato = Contato(nome, telefone, datanasc, email)

        Agenda(contato)

        print("\nContato criado com sucesso!\n")

    except Exception as erro:
        print(f"Erro ao criar contato: {erro}")


def criar_contato_emergencia():
    try:
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        datanasc = ler_data("Data de nascimento (dd/mm/aaaa): ")
        email = input("E-mail: ")

        contato = ContatoEmergencia(
            nome,
            telefone,
            datanasc,
            email
        )

        Agenda(contato)

        print("\nContato de emergência criado!\n")

    except Exception as erro:
        print(f"Erro: {erro}")


def listar_contatos():

    contatos = Agenda.contatos()

    if not contatos:
        print("\nNenhum contato cadastrado.\n")
        return

    print("\n=== CONTATOS ===\n")

    for indice, contato in enumerate(contatos):
        print(f"Contato #{indice}")
        print(contato)
        print("-" * 30)


def editar_contato():

    contatos = Agenda.contatos()

    if not contatos:
        print("\nNão há contatos cadastrados.\n")
        return

    listar_contatos()

    try:
        indice = int(input("Digite o índice do contato: "))

        contato = contatos[indice]

        novo_nome = input("Novo nome: ")
        novo_telefone = input("Novo telefone: ")
        novo_email = input("Novo e-mail: ")

        contato.nome = novo_nome
        contato.telefone = novo_telefone
        contato.email = novo_email

        print("\nContato atualizado!\n")

    except (ValueError, IndexError):
        print("Índice inválido!")


def criar_evento():

    contatos = Agenda.contatos()

    if not contatos:
        print("\nCadastre um contato antes de criar eventos.\n")
        return

    try:
        descricao = input("Descrição do evento: ")
        data_inicio = ler_data("Data início (dd/mm/aaaa): ")
        data_fim = ler_data("Data fim (dd/mm/aaaa): ")

        listar_contatos()

        indice = int(input("Escolha o índice do contato: "))

        contato = contatos[indice]

        evento = Evento(
            descricao,
            data_inicio,
            data_fim,
            contato
        )

        Agenda(evento)

        print("\nEvento criado com sucesso!\n")

    except (ValueError, IndexError):
        print("Erro ao criar evento!")


def listar_eventos():

    eventos = Agenda.eventos()

    if not eventos:
        print("\nNenhum evento cadastrado.\n")
        return

    print("\n=== EVENTOS ===\n")

    for evento in eventos:
        print(evento.get_informacoes())
        print("-" * 30)


while True:

    print("""
========= AGENDA =========

1 - Criar contato
2 - Editar contato
3 - Listar contatos
4 - Criar contato de emergência
5 - Criar evento
6 - Listar eventos
7 - Sair
""")

    opcao = input("Escolha uma opção: ")

    match opcao:

        case "1":
            criar_contato()

        case "2":
            editar_contato()

        case "3":
            listar_contatos()

        case "4":
            criar_contato_emergencia()

        case "5":
            criar_evento()

        case "6":
            listar_eventos()

        case "7":
            print(
                f"\nTotal de eventos criados: "
                f"{Evento.get_total_eventos()}"
            )

            print("Encerrando sistema...")
            break

        case _:
            print("Opção inválida!")
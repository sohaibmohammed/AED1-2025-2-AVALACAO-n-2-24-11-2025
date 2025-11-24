
from torre import Torre
from apartamento import Apartamento
from filaEspera import FilaEspera



def main():
    torres = []
    apartamentos = []
    fila = FilaEspera()

    while True:
        print("\n========= MENU =========")
        print("1 - Cadastrar Torre")
        print("2 - Cadastrar Apartamento")
        print("3 - Adicionar Apartamento à Fila de Espera")
        print("4 - Dar Vaga de Garagem ao Próximo da Fila")
        print("5 - Mostrar Fila de Espera")
        print("6 - Sair")
        print("========================")

        opcao = input("Escolha uma opção: ")

        # 1) Cadastrar torre
        if opcao == "1":
            id_t = input("ID da Torre: ")
            nome_t = input("Nome da Torre: ")
            endereco_t = input("Endereço: ")
            torre = Torre(id_t, nome_t, endereco_t)
            torres.append(torre)
            print("Torre cadastrada com sucesso!")

        # 2) Cadastrar apartamento
        elif opcao == "2":
            if not torres:
                print("Cadastre uma torre antes!")
                continue

            id_a = input("ID do Apartamento: ")
            numero_a = input("Número do Apartamento: ")
            vaga = None

            print("\nTorres cadastradas:")
            for i, t in enumerate(torres):
                print(f"{i} - {t.nome}")

            torre_escolhida = int(input("Escolha o índice da torre: "))
            torre = torres[torre_escolhida]

            apt = Apartamento(id_a, numero_a, vaga, torre)
            apartamentos.append(apt)
            print("Apartamento cadastrado!")

        # 3) Coloca apartamento na fila
        elif opcao == "3":
            if not apartamentos:
                print("Nenhum apartamento cadastrado.")
                continue

            print("\nApartamentos disponíveis:")
            for i, a in enumerate(apartamentos):
                print(f"{i} - Apto {a.numero} / Torre {a.torre.nome}")

            index = int(input("Escolha o índice do apartamento: "))
            fila.adicionar_apartamento(apartamentos[index])

        # 4) Dar vaga de garagem
        elif opcao == "4":
            vaga = input("Informe o número da vaga: ")
            fila.retirar_apartamento(vaga)

        # 5) Mostrar fila
        elif opcao == "5":
            fila.imprimir_fila()

        # 6) Sair
        elif opcao == "6":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida! Tente novamente.")

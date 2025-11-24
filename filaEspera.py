from apartamento import Apartamento

class FilaEspera:
    def __init__(self):
        self.fila = []

    def adicionar_apartamento(self, apartamento: Apartamento):
        self.fila.append(apartamento)
        print(f"Apartamento {apartamento.numero} adicionado à fila de espera.")

    def retirar_apartamento(self, numero_vaga):
        if not self.fila:
            print("A fila de espera está vazia.")
            return None

        apt = self.fila.pop(0)  # Retira o primeiro da fila
        apt.vaga_garagem = numero_vaga
        print(f"Apartamento {apt.numero} recebeu a vaga {numero_vaga}.")
        return apt

    def imprimir_fila(self):
        if not self.fila:
            print("A fila de espera está vazia.")
            return

        print("\n--- FILA DE ESPERA ---")
        for i, apt in enumerate(self.fila, start=1):
            print(f"{i}) Apartamento {apt.numero} - Torre {apt.torre.nome}")
        print("----------------------\n")

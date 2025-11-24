from torre import Torre


class Apartamento:
    def __init__(self, id, numero, vaga_garagem, torre: Torre):
        self.id = id
        self.numero = numero
        self.vaga_garagem = vaga_garagem  # Pode iniciar como None
        self.torre = torre

    def __str__(self):
        return (f"Apartamento {self.numero} (ID: {self.id}), "
                f"Torre: {self.torre.nome}, Vaga: {self.vaga_garagem}")


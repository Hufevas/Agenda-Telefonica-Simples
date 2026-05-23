from contato import Contato


class ContatoEmergencia(Contato):

    def __init__(self, nome, telefone, datanasc, email, prioridade=True):
        super().__init__(nome, telefone, datanasc, email)
        self._prioridade = prioridade

    @property
    def prioridade(self):
        return self._prioridade

    def __str__(self):
        return (
            f"{super().__str__()}\n"
            f"Prioridade: {self.prioridade}"
        )
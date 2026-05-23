from contato import Contato
from evento import Evento


class Agenda:

    __contatos = []
    __eventos = []

    def __init__(self, item=None):

        if isinstance(item, Contato):
            Agenda.__contatos.append(item)

        elif isinstance(item, Evento):
            Agenda.__eventos.append(item)

    @staticmethod
    def contatos():
        return Agenda.__contatos

    @staticmethod
    def eventos():
        return Agenda.__eventos
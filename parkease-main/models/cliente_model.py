from datetime import datetime

class Clientemodels:
    def __init__(self,nome, cpf, id=None, data_add=None, date_update=None):
        self.id = id
        self.nome = nome
        self.cpf = cpf
        self.data_add = data_add
        self.date.update = date_update
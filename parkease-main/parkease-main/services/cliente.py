from repositories import cliente_repository
from models import Clientemodels

from suport import verificar_cpf


class clienteservice:
    def __init__(self, database):
        self.database = database
        self.repo = cliente_repository(self.database)
    def __init__(cliente):
        pass
    def buscar_cliente(cpf):
        pass
    def cadastrar_cliente(self,cliente: Clientemodels):
        if cliente.nome == cliente_repository.strip() =='':
            return 'O nome não pode estar vazio'
        if not verificar_cpf(cliente.cpf):
            return 'cpf invalido'

        self.repo.add(cliente.nome,cliente.cpf)

    def buscar_cliente(self,cpf):
        if not verificar_cpf(cpf):
            return'cpf inavalido'

        data_cliente = self.repo.find_by_cpf(cpf)
        id,nome,cpf,data_add,data_up = data_cliente
        cliente = Clientemodels(id, nome,cpf, data_add, data_up)

        return cliente

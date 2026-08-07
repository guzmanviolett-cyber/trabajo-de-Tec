from .repository import Repository

class ClienteRepository(Repository):

    def __init__(self, database):
        super().__init__(database)

    def add(self, nome, cpf):

        query = '''INSERT INTO cliente (nome, cpf) VALUES ('{nome}', '{cpf}')'''.format(nome=nome, cpf=cpf)

        self.database.execute(query)

    def update(self, id, nome, cpf):
        query = '''
                UPDATE cliente SET nome = '{nome}', cpf = '{cpf}' date_update = NOW() WHERE id = UUID_TO_BIN('{id}', 1) 
                '''.format(id = id, nome = nome, cpf = cpf)
        self.database.execute(query)

    def delete(self, id):
        query = '''
                DELETE FROM cliente WHERE id = {id}
                '''.format(id=id)
        
        self.database.execute(query)

    def find_by_cpf(self, cpf):
        query = '''
                SELECT 
                    BIN_TO_UUID(id, 1) as id,
                    nome,
                    cpf,
                    data_add,
                    date_update
                    FROM cliente 
                    WHERE id = UUID_TO_BIN('{cpf}', 1)
                    '''.format(cpf = cpf)
        
        data = self.database.search_one(query)
        return data

    def find_all(self):
        query = '''
                SELECT 
                    BIN_TO_UUID(id, 1) as id,
                    nome,
                    cpf,
                    data_add,
                    date_update
                    FROM cliente'''
        
        data = self.database.search_all(query)
        return data

if __name__ == '__main__':
    from db.db import DataBase

    database =  DataBase(
        host="localhost",
        user="app_parkease",
        password="senhasegura123",
        database="parkease"
        )
    
    cliente_repo = ClienteRepository(database)

    # cliente_repo.add('Hercules', '12312312366')
    # clientes = cliente_repo.find_all()

    # print(clientes)
    # for cliente in clientes:
    #     print(cliente)

    id = '9a165bed-8f6e-11f1-a603-3024a9fba9bf'
    # cliente = cliente_repo.find_by_id(id)
    # print(cliente)

    # cliente_repo.update(id = id, nome='Zeus', cpf='12312312366')

    # cliente = cliente_repo.find_by_id(id)
    # print(cliente)

    cliente_repo.delete(id)
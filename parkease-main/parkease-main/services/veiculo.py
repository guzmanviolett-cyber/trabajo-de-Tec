from repositories import cliente_repository
from models import veiculomodel

class Veiculoservice:
    def __init__(self, database):
        self.database = database
        self.repo = cliente_repository(self.database)

    def cadastrar
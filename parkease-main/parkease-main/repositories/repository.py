from abc import ABC, abstractmethod

class Repository(ABC):

    def __init__(self, database):
        self.database = database

    @abstractmethod
    def find_by_id(self):
        pass

    @abstractmethod
    def find_all(self):
        pass

    @abstractmethod
    def update(self):
        pass

    @abstractmethod
    def delete(self):
        pass

    @abstractmethod
    def add(self):
        pass
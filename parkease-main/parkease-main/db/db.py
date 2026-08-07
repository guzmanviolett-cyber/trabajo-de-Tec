import mysql.connector

class DataBase:

    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database

    def __make_conection(self):    
        self.conn = mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database
        )

        return self.conn
    
    def __end_conection(self):
        self.conn.close()

    def __make_cursor(self):
        self.__make_conection()
        self.cursor = self.conn.cursor()
        return self.cursor

    def __end_cursor(self):
        self.cursor.close()

    def search_all(self, sql):
        self.__make_cursor()
        self.cursor.execute(sql)

        data = self.cursor.fetchall()

        self.__end_cursor()
        self.__end_conection()

        return data
    
    def search_one(self, sql):
        self.__make_cursor()
        self.cursor.execute(sql)

        data = self.cursor.fetchone()
        
        self.__end_cursor()
        self.__end_conection()

        return data
    
    def execute(self, sql):
        self.__make_cursor()
        
        self.cursor.execute(sql)
        self.conn.commit()

        self.__end_cursor()
        self.__end_conection()
        
if __name__ == '__main__':
    database =  DataBase(
        host="localhost",
        user="app_parkease",
        password="senhasegura123",
        database="parkease"
        )
    
    print(database.search_one('SELECT VERSION()'))
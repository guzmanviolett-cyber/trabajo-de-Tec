-- criando um usuario
create user 'app_parkease'@'localhost' IDENTIFIED BY 'senhasegura123'; 

-- dando as permições de quais comandos esse usuário pode executar
GRANT SELECT, UPDATE, INSERT ON parkease.* TO 'app_parkease'@'localhost'; 

-- Atualizando os usuários do banco de dados
FLUSH PRIVILEGES;

SHOW GRANTS FOR 'app_parkease'@'localhost';
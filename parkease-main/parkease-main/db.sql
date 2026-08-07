CREATE DATABASE IF NOT EXISTS parkease;

USE parkease;

CREATE TABLE IF NOT EXISTS cliente(
	id BINARY(16) PRIMARY KEY DEFAULT (UUID_TO_BIN(UUID(), 1)),
    nome VARCHAR(100) NOT NULL,
    CPF VARCHAR(11) NOT NULL UNIQUE,
    data_add DATETIME DEFAULT NOW(),
    date_update DATETIME
    );

CREATE TABLE IF NOT EXISTS tipo_veiculo(
	id INT AUTO_INCREMENT PRIMARY KEY,
    tipo_veiculo VARCHAR(50) NOT NULL,
    valor_por_hora FLOAT NOT NULL,
    data_add DATETIME DEFAULT NOW(),
    data_update DATETIME
    );

CREATE TABLE IF NOT EXISTS veiculo(
	id BINARY(16) PRIMARY KEY DEFAULT (UUID_TO_BIN(UUID(), 1)),
    placa VARCHAR(7),
    modelo VARCHAR(50),
    id_tipo_veiculo int NOT NULL,
	id_cliente BINARY(16) NOT NULL,
    data_add DATETIME DEFAULT NOW(),
    data_update DATETIME,
    
    CONSTRAINT fk_veiculo_cliente FOREIGN KEY (id_cliente) REFERENCES cliente(id),
    CONSTRAINT fk_veiculo_tipo_veiculo FOREIGN KEY (id_tipo_veiculo) REFERENCES tipo_veiculo(id)
    );
    
CREATE TABLE IF NOT EXISTS vaga(
	id BINARY(16) PRIMARY KEY DEFAULT (UUID_TO_BIN(UUID(), 1)),
    cod_vaga VARCHAR(4) UNIQUE,
    status VARCHAR(7),
    id_tipo_veiculo int NOT NULL,
    data_add DATETIME DEFAULT NOW(),
    data_update DATETIME,
    
    CONSTRAINT fk_vaga_tipo_veiculo FOREIGN KEY (id_tipo_veiculo) REFERENCES tipo_veiculo(id)
    );
    
CREATE TABLE IF NOT EXISTS entrada_saida(
	id BINARY(16) PRIMARY KEY DEFAULT (UUID_TO_BIN(UUID(), 1)),
    entrada DATETIME DEFAULT NOW(),
    saida DATETIME,
    id_veiculo BINARY(16) NOT NULL,
    id_vaga BINARY(16) NOT NULL,
    data_add DATETIME DEFAULT NOW(),
    data_update DATETIME,
    
    CONSTRAINT fk_entrada_saida_veiculo FOREIGN KEY (id_veiculo) REFERENCES veiculo(id),
    CONSTRAINT fk_entrada_saida_vaga FOREIGN KEY (id_vaga) REFERENCES vaga(id)
);  
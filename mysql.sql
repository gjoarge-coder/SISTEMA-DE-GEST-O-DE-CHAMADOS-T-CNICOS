CREATE database suporte;

use suporte;

create table chamados(
	id INT auto_increment primary key,
    titulo VARCHAR(255) NOT NULL,
    descricao text,
    prioridade VARCHAR(50),
    status VARCHAR(50),
    tecnico VARCHAR(100)
    );


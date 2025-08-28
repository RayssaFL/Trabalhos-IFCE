create schema agenciaviagens;

use agenciaviagens;

create table passageiro
	(
		nome varchar (50) not null,
        sobrenome varchar (100) not null,
        cpf char (11) not null,
        data_nasc date not null,
        sexo char,
        email varchar (50),
        telefone char (13) not null,
        constraint pk_passageiro primary key (cpf)
	);
    
create table rota
	(
		cod_rota varchar (50) not null,
        horas_viagem int,
        origem varchar (100),
        destino varchar (100),
        constraint pk_rota primary key (cod_rota)
    );
    
create table passagem 
	(
		num int not null,
        cpf_p char (11) not null,
        preco decimal (7, 2) not null,
        assento char,
        codrt varchar (50) not null,
        hora_parti time not null,
        hora_chega time not null,
        data_viagem date not null,
        constraint pk_passagem primary key (num),
        constraint fk_passagem_cpf foreign key (cpf_p)
			references passageiro (cpf),
		constraint fk_passagem_cod_rota foreign key (codrt)
			references rota (cod_rota)
    );
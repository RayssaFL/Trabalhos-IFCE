use agenciaviagens;

insert into passageiro values
	('Matilda', 'Schneinder', '09449306924', '1977-07-13', 'F', 'tildinha09@gmail.com', '(85)99584025'),
    ('Juan', 'Soares', '05185452076', '1997-01-12', 'M', 'juansoaa@hotmail.com', '(11)98524320'),
    ('Polyanna', 'Apolonio', '08564592802', '2006-12-12', 'F', 'polyapolo021@gmail.com', '(88)99452528'),
    ('Lauren', 'Jauregui', '02199704582', '1997-06-27', 'F', 'lawlawjau098@gmail.com', '(21)99852024'),
    ('Carlos', 'Sainz', '05782951006', '1994-09-01', 'M', 'carlossainzjr@ferrari.piloto.com', '(85)85472106');
    
insert into rota values
	('0001i', '5', 'Boston', 'Virginia'),
    ('0204br', '7', 'Tauá', 'Fortaleza'),
    ('0567br', '9', 'Tauá', 'Recife'),
    ('0089br', '13', 'Fortaleza', 'Rio de Janeiro'),
    ('0076i', '22', 'Imola', 'São Paulo');
    
insert into passagem values
	('00001', '09449306924', 120.51, '2', '0001i', '14:30:00', '19:30:00', '2023-11-10'),
    ('00022', '05185452076', '84.00', '1', '0204br', '10:00:00', '17:00:00', '2024-03-06'),
    ('00567', '08564592802', 706.00, '3', '0567br', '7:00:00', '16:00:00', '2023-08-01'),
    ('02020', '02199704582', 2520.85, '4', '0089br', '8:00:00', '21:00:00', '2023-02-25'),
    ('08425', '05782951006', 9999.25, '5', '0076i', '2:00:00', '00:00:00', '2023-12-01');

update passagem
set data_viagem = '2023-09-01'
where passagem.num = '08425';

update passagem
set data_viagem = '2023-12-12'
where passagem.num = '00567'
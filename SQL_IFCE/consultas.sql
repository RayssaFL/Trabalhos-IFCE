use agenciaviagens;

select p.nome, p.sobrenome, pa.preco
from passageiro as p
	inner join passagem as pa on pa.cpf_p = p.cpf
where pa.preco > 500.00;

select p.nome, p.sobrenome
from passageiro as p, passagem as pa
where p.cpf = pa.cpf_p and pa.data_viagem between '2023-01-01' and '2023-12-31';

select sum(pa.preco) as lucro_anual
from passagem as pa
where pa.data_viagem between '2023-01-01' and '2023-12-31';
import mysql.connector
from mysql.connector import Error

def create_server_connection(host_name, user_name, user_password):
    connection = None
    try:
        connection = mysql.connector.connect(
            host=host_name,
            user=user_name,
            passwd=user_password
        )
        print("MySQL Database connection successful")
    except Error as err:
        print(f"Error: '{err}'")
    return connection

def execute_insert(connection, query, args):
    cursor = connection.cursor()
    try:
        cursor.execute(query, args)
        connection.commit()
        print("Insert successful")
    except Error as err:
        print(f"Error: '{err}'")

def read_query(connection, query):
    cursor = connection.cursor()
    result = None
    try:
        cursor.execute(query)
        result = cursor.fetchall()
        return result
    except Error as err:
        print(f"Error: '{err}'")

if __name__ == '__main__':    
    opcao = -1
    con = create_server_connection('localhost', 'root', '08082005')
    while opcao != '0':
        print('Digite uma opção:')
        print('0 - sair')
        print('1 - Cadastrar Passageiro')
        print('2 - Cadastrar Rota')
        print('3 - Cadastrar Passagem')
        print('4 - Consultar Passageiro')
        print('5 - Consultar Rota')
        print('6 - Consultar Passagem')
        opcao = input()
        if opcao == '1':
            print('Informe seu nome:')
            nome = input()
            print('Informe seu sobrenome:')
            sobrenome = input()
            print('Informe seu CPF:')
            cpf = input()
            print('Informe sua Data de Nascimento:')
            datanasc = input()
            print('Informe o sexo (F ou M):')
            sexo = input()
            print('Informe seu e-mail:')
            email = input()
            print('Informe o número de telefone:')
            telefone = input()         
            insert_passageiros = "insert into agenciaviagens.passageiro values(%s, %s, %s, %s, %s, %s, %s);"
            valores_passageiros = (nome, sobrenome, cpf, datanasc, sexo, email, telefone)
            execute_insert(con, insert_passageiros, valores_passageiros)
            #execute_query(con, query)
        elif opcao == '2':
            print('inserir código de rota: ')
            cod_rota = input()
            print('Informe as horas de viagem:')
            horas_viagem = input()
            print('Informe a origem:')
            origem = input()
            print('Informe o destino:')
            destino = input()         
            insert_rota = "insert into agenciaviagens.rota values(%s, %s, %s, %s);"
            valores_rota = (cod_rota, horas_viagem, origem, destino)
            execute_insert(con, insert_rota, valores_rota)
        elif opcao == '3':
            print('inserir número de passagem:')
            numero = input()
            print('Informe o CPF do passageiro:')
            cpf_p = input()
            print('Informe o preço:')
            preco = input()
            print('Informe o assento:')
            assento = input()
            print('Informe o código da rota:')
            codrt = input()
            print('Informe a hora de partida:')
            hora_parti = input()
            print('Informe a hora de chegada:')
            hora_chega = input()
            print('Informe a data da viagem:')
            data_viagem = input()         
            insert_passagem = "insert into agenciaviagens.passagem values(%s, %s, %s, %s, %s, %s, %s, %s);"
            valores_passagem = (numero, cpf_p, preco, assento, codrt, hora_parti, hora_chega, data_viagem)
            execute_insert(con, insert_passagem, valores_passagem)
        elif opcao == '4':
            print('consultar passageiro')
            print('Digite um CPF:')
            CPF_consulta = input()
            consulta_passageiro = "select * from agenciaviagens.passageiro where cpf = " + CPF_consulta + ";"
            resultado = read_query(con, consulta_passageiro)           
            for r in resultado:
                print(r)            
        elif opcao == '5':
            print('consultar rota')
            print('Digite um código de rota:')
            cod_rota_consulta = input()
            consulta_rota = "select * from agenciaviagens.rota where cod_rota = '" + cod_rota_consulta + "';"
            resultado = read_query(con, consulta_rota) 
            for r in resultado:
                print(r)
        elif opcao == '6':
            print('consultar passagem')
            print('Digite o número da passagem:')
            numero_consulta = input()
            consulta_passagem = "select * from agenciaviagens.passagem where num = '" + numero_consulta + "';"
            resultado = read_query(con, consulta_passagem) 
            con = create_server_connection('localhost', 'root', '08082005')
            print(con)
            #result = read_query(con, 'select * from agenciaviagens.passagem')
            for r in resultado:
                print(r)
    print('Obrigado por utilizar o sistema.')
    con.close()
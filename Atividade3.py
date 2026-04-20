#importar a biblioteca
import sqlite3

#conexao
conexao = sqlite3.connect("database.db")
conexao.execute("PRAGMA foreing_keys = ON")
cursor = conexao.cursor()

#CRIAR A TABELA
cursor.execute("""CREATE TABLE if not exists cliente(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nome VARCHAR(50) NOT NULL,
               email VARCHAR(50) NOT NULL
)""")

cursor.execute("""CREATE TABLE if not exists produto(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nomeproduto VARCHAR(50) NOT NULL,
               estoque VARCHAR(50) NOT NULL,
               preco DECIMAL NOT NULL
               )""")

cursor.execute("""CREATE TABLE if not exists vendas(
               id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
               idCliente INTEGER,
               dataVenda DATE,
               total DECIMAL NOT NULL,
               FOREIGN KEY(idCliente) REFERENCES cliente(idcliente)
               )""")



#INSERIR DADOS
cursor.execute("""INSERT INTO produto(
               nomeproduto,estoque,preco) VALUES 
               ('mouse','100',10.99),('fone','80',70.99),('teclado','50',199.99),
               ('monitor OLED 160hz','10',950.00),('placa de vídeo 6090RTX','10',12.999)
               """)

cursor.execute("""INSERT INTO cliente(nome,email) VALUES
               ('artur','arturdias@gmail.com'),
               ('Eduardo','eduardomelo@gmail.com'), 
               ('Jonathas','jonathasilva@gmail.com'),
               ('Natanel','natanaelsá@gmail.com'),
               ('tiago','tiagorodrigues@gmail.com')
               """)


cursor.execute("""INSERT INTO vendas(total,dataVenda) VALUES
               (1000.99,'10_08_2025'),
               (2200.00, DATE('now')),
               (1500,'23_04_2025')
               """)




#UPDATE
cursor.execute("""
               UPDATE produto SET preco = 10.99
                WHERE id = 1""")

cursor.execute("""
               UPDATE produto SET estoque = 100
                WHERE id = 1""")

cursor.execute("""
               UPDATE cliente SET nome = 'artur'
                WHERE id = 1""")

conexao.commit()

# query = cursor.execute("SELECT * FROM cliente")
# print(query.fetchall())

# queryproduto = cursor.execute("SELECT * FROM produto")
# print(queryproduto.fetchall())

# queryproduto2 = cursor.execute("SELECT nome, preco FROM produto")
# print(queryproduto2.fetchall())


# queryproduto3 = cursor.execute("SELECT * FROM produto where preco > 100" )
# print(queryproduto3.fetchall())
#SELECT * FROM cliente ORDER BY nome ASC;x

queryproduto4 = cursor.execute("SELECT * FROM cliente ORDER BY nome DESC" )
print(queryproduto4.fetchall())


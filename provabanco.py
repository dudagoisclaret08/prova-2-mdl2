import sqlite3 

conexao = sqlite3.connect("escola.db")
cursor = conexao.cursor()


# cursor.execute("""
# CREATE TABLE IF NOT EXISTS alunos (
#     id INTEGER PRIMARY KEY,
#     nome TEXT NOT NULL,
#     idade INTEGER,
#     email TEXT           
# )
# """)

# cursor.execute("INSERT INTO alunos (id, nome, idade, email) VALUES (?,?,?,?)", (1, 'João', 12, '172737@aluno.com'))
# cursor.execute("INSERT INTO alunos (id, nome, idade, email) VALUES (?,?,?,?)", (2, 'Maria', 13, '11666628@aluno.com'))
# cursor.execute("INSERT INTO alunos (id, nome, idade, email) VALUES (?,?,?,?)", (3, 'Lucas', 14, '235586959@aluno.com'))


# cursor.execute("SELECT * FROM alunos WHERE id = 2")
# alunos = cursor.fetchall()

# for alunos in alunos:
#     print(alunos)


# cursor.execute("UPDATE alunos SET nome = 'Eduardo' WHERE nome = 'João'")

cursor.execute("DELETE FROM alunos WHERE nome = 'Maria'")


conexao.commit()
conexao.close()



"""
EXEMPLO DE LABORATORIO - VERSAO CORRIGIDA

Mesma funcao de login do app_vulneravel.py, agora usando consulta
parametrizada. O banco trata a entrada do usuario como dado, nunca como
parte do comando SQL, o que mitiga o SQL Injection.

Observacao: em um sistema real, a senha nunca deve ser comparada em texto
puro. O certo e guardar apenas o hash da senha (ex.: bcrypt/argon2) e
comparar o hash. Aqui o foco e demonstrar a correcao do SQL Injection.
"""

import sqlite3


def login(usuario, senha):
    conexao = sqlite3.connect("lab.db")
    cursor = conexao.cursor()

    # SEGURO: os valores entram por parametros (?), nao por concatenacao.
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))

    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None


if __name__ == "__main__":
    nome = input("Usuario: ")
    pwd = input("Senha: ")
    print("Acesso liberado" if login(nome, pwd) else "Acesso negado")

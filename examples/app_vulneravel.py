"""
EXEMPLO DE LABORATÓRIO - CÓDIGO PROPOSITALMENTE VULNERÁVEL

Este arquivo existe apenas para demonstrar uma falha de SQL Injection e
praticar a análise com o GuardAI em ambiente controlado. NÃO use este
padrao em producao. A versao corrigida esta em app_corrigido.py.
"""

import sqlite3


def login(usuario, senha):
    conexao = sqlite3.connect("lab.db")
    cursor = conexao.cursor()

    # VULNERAVEL: a query e montada concatenando a entrada do usuario.
    # Um valor como  ' OR '1'='1  faz a condicao ser sempre verdadeira
    # e burla a autenticacao (SQL Injection).
    query = (
        "SELECT * FROM usuarios WHERE usuario = '"
        + usuario
        + "' AND senha = '"
        + senha
        + "'"
    )
    cursor.execute(query)

    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None


if __name__ == "__main__":
    nome = input("Usuario: ")
    pwd = input("Senha: ")
    print("Acesso liberado" if login(nome, pwd) else "Acesso negado")

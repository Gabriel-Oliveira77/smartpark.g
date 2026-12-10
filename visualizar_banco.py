import sqlite3
from contextlib import closing
import config


def listar_tabelas(conn):
    cur = conn.execute(
        "SELECT name FROM sqlite_master "
        "WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
    )
    return [linha[0] for linha in cur.fetchall()]


def mostrar_tabela(conn, nome):
    cur = conn.execute(f"SELECT * FROM {nome}")
    colunas = [c[0] for c in cur.description]
    linhas = cur.fetchall()

    # largura de cada coluna = maior texto (cabeçalho ou dado)
    larguras = [len(c) for c in colunas]
    for linha in linhas:
        for i, valor in enumerate(linha):
            texto = "" if valor is None else str(valor)
            larguras[i] = max(larguras[i], len(texto))

    separador = "+" + "+".join("-" * (l + 2) for l in larguras) + "+"

    print()
    print(f"TABELA: {nome}  ({len(linhas)} registro(s))")
    print(separador)
    print("| " + " | ".join(c.ljust(larguras[i]) for i, c in enumerate(colunas)) + " |")
    print(separador)
    for linha in linhas:
        textos = ["" if v is None else str(v) for v in linha]
        print("| " + " | ".join(t.ljust(larguras[i]) for i, t in enumerate(textos)) + " |")
    print(separador)


def main():
    with closing(sqlite3.connect(config.NOME_BANCO)) as conn:
        tabelas = listar_tabelas(conn)
        if not tabelas:
            print("Nenhuma tabela encontrada. Rode o main.py primeiro.")
            return
        print(f"Banco de dados: {config.NOME_BANCO}")
        for nome in tabelas:
            mostrar_tabela(conn, nome)


main()

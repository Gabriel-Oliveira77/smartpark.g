import sqlite3
from contextlib import closing
from datetime import datetime
import config


def conectar():
    return sqlite3.connect(config.NOME_BANCO)


def criar_tabelas():
    with closing(conectar()) as conn:
        with conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS movimentacoes (
                    id       INTEGER PRIMARY KEY AUTOINCREMENT,
                    placa    TEXT NOT NULL,
                    entrada  TEXT NOT NULL,
                    saida    TEXT,
                    horas    INTEGER,
                    valor    REAL
                )
            """)


def contar_ocupadas():
    # veículo estacionado = registro ainda sem horário de saída
    with closing(conectar()) as conn:
        cur = conn.execute("SELECT COUNT(*) FROM movimentacoes WHERE saida IS NULL")
        return cur.fetchone()[0]


def veiculo_estacionado(placa):
    with closing(conectar()) as conn:
        cur = conn.execute(
            "SELECT 1 FROM movimentacoes WHERE placa = ? AND saida IS NULL", (placa,)
        )
        return cur.fetchone() is not None


def registrar_entrada(placa):
    agora = datetime.now().isoformat(timespec="seconds")
    with closing(conectar()) as conn:
        with conn:
            conn.execute(
                "INSERT INTO movimentacoes (placa, entrada) VALUES (?, ?)",
                (placa, agora),
            )


def registrar_saida(placa, horas, valor):
    agora = datetime.now().isoformat(timespec="seconds")
    with closing(conectar()) as conn:
        with conn:
            conn.execute(
                "UPDATE movimentacoes SET saida = ?, horas = ?, valor = ? "
                "WHERE placa = ? AND saida IS NULL",
                (agora, horas, valor, placa),
            )


def total_entradas():
    with closing(conectar()) as conn:
        return conn.execute("SELECT COUNT(*) FROM movimentacoes").fetchone()[0]


def total_saidas():
    with closing(conectar()) as conn:
        return conn.execute(
            "SELECT COUNT(*) FROM movimentacoes WHERE saida IS NOT NULL"
        ).fetchone()[0]


def faturamento_total():
    with closing(conectar()) as conn:
        cur = conn.execute("SELECT COALESCE(SUM(valor), 0) FROM movimentacoes")
        return float(cur.fetchone()[0])

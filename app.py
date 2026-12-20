"""Login de laboratório educacional; use apenas dados fictícios."""

import getpass
import hashlib
import hmac
import secrets
import sqlite3

_ITERACOES_PBKDF2 = 600_000

# Credenciais de demonstração: não reutilize nem use em produção.
_USUARIOS_DEMO = (
    ("admin", "senha_lab_123"),
    ("aluno", "teste_lab_456"),
)


def _derivar_hash_senha(senha: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        _ITERACOES_PBKDF2,
    )


def criar_banco_lab() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            usuario TEXT NOT NULL UNIQUE,
            salt BLOB NOT NULL,
            senha_hash BLOB NOT NULL
        )
        """
    )

    for usuario, senha in _USUARIOS_DEMO:
        salt = secrets.token_bytes(16)
        senha_hash = _derivar_hash_senha(senha, salt)
        conn.execute(
            "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
            (usuario, salt, senha_hash),
        )

    conn.commit()
    return conn


def login(conn: sqlite3.Connection, usuario: str, senha: str):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return None
    if not usuario or not senha or len(usuario) > 128 or len(senha) > 1024:
        return None

    registro = conn.execute(
        "SELECT id, usuario, salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()
    if registro is None:
        return None

    id_usuario, nome_usuario, salt, hash_armazenado = registro
    hash_informado = _derivar_hash_senha(senha, salt)
    if not hmac.compare_digest(hash_informado, hash_armazenado):
        return None

    return id_usuario, nome_usuario


if __name__ == "__main__":
    conexao = criar_banco_lab()
    try:
        usuario = input("Usuário: ")
        senha = getpass.getpass("Senha: ")
        resultado = login(conexao, usuario, senha)
        if resultado:
            print(f"Acesso permitido: {resultado[1]}")
        else:
            print("Credenciais inválidas.")
    finally:
        conexao.close()

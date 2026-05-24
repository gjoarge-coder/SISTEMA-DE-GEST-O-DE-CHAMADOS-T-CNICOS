from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import mysql.connector

app = FastAPI()

class Chamado(BaseModel):
    titulo: str = Field(min_length=1)
    descricao: str
    prioridade: str
    tecnico: str

def conectar():
    conexao = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="suporte"
    )

    return conexao

@app.post("/chamados")
def abrir_chamado(chamado: Chamado):

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    INSERT INTO chamados
    (titulo, descricao, prioridade, status, tecnico)
    VALUES (%s, %s, %s, %s, %s)
    """

    valores = (
    chamado.titulo,
    chamado.descricao,
    chamado.prioridade,
    "aberto",
    chamado.tecnico
)

    try:
        cursor.execute(sql, valores)
        conexao.commit()
        return {
            "mensagem": "Chamado aberto com sucesso",
            "id": cursor.lastrowid
        }

    finally:
        cursor.close()
        conexao.close()

@app.get("/chamados")
def listar_chamados():
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    sql = "SELECT * FROM chamados"

    try:
        cursor.execute(sql)
        chamados = cursor.fetchall()
        return chamados

    finally:
        cursor.close()
        conexao.close()

@app.put("/chamados/{id}")
def atualizar_status(id: int, status: str):

    conexao = conectar()

    cursor = conexao.cursor()

    sql = """
    UPDATE chamados
    SET status = %s
    WHERE id = %s
    """

    valores = (status, id)

    try:

        cursor.execute(sql, valores)

        conexao.commit()

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Chamado não encontrado"
            )

        return {
            "mensagem": "Status atualizado"
        }

    finally:
        cursor.close()
        conexao.close()


@app.put("/chamados/encerrar/{id}")
def encerrar_chamado(id: int):

    conexao = conectar()

    cursor = conexao.cursor()

    sql = """
    UPDATE chamados
    SET status = %s
    WHERE id = %s
    """

    valores = ("encerrado", id)

    try:

        cursor.execute(sql, valores)

        conexao.commit()

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Chamado não encontrado"
            )

        return {
            "mensagem": "Chamado encerrado"
        }

    finally:
        cursor.close()
        conexao.close()

@app.get("/chamados/encerrados")
def listar_encerrados():

    conexao = conectar()

    cursor = conexao.cursor(dictionary=True)

    sql = """
    SELECT * FROM chamados
    WHERE status = %s
    """

    valores = ("encerrado",)

    try:

        cursor.execute(sql, valores)

        chamados = cursor.fetchall()

        return chamados

    finally:
        cursor.close()
        conexao.close()




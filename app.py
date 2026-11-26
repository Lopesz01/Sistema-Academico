from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "chave-simples-para-mensagens"
BANCO = "alunos.db"

def conectar():
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao

def criar_tabela():
    with conectar() as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS alunos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                cpf TEXT NOT NULL,
                email TEXT NOT NULL,
                telefone TEXT NOT NULL,
                curso TEXT NOT NULL,
                periodo TEXT NOT NULL
            )
        """)

@app.route("/")
def inicio():
    with conectar() as conexao:
        alunos = conexao.execute("SELECT * FROM alunos ORDER BY nome").fetchall()
    return render_template("index.html", alunos=alunos)

@app.route("/adicionar", methods=["POST"])
def adicionar():
    dados = (
        request.form["nome"].strip(),
        request.form["cpf"].strip(),
        request.form["email"].strip(),
        request.form["telefone"].strip(),
        request.form["curso"].strip(),
        request.form["periodo"].strip()
    )
    if not all(dados):
        flash("Preencha todos os campos.")
        return redirect(url_for("inicio"))

    with conectar() as conexao:
        conexao.execute("""
            INSERT INTO alunos (nome, cpf, email, telefone, curso, periodo)
            VALUES (?, ?, ?, ?, ?, ?)
        """, dados)
    flash("Aluno cadastrado com sucesso!")
    return redirect(url_for("inicio"))

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    with conectar() as conexao:
        aluno = conexao.execute("SELECT * FROM alunos WHERE id = ?", (id,)).fetchone()
        if aluno is None:
            flash("Aluno não encontrado.")
            return redirect(url_for("inicio"))

        if request.method == "POST":
            dados = (
                request.form["nome"].strip(),
                request.form["cpf"].strip(),
                request.form["email"].strip(),
                request.form["telefone"].strip(),
                request.form["curso"].strip(),
                request.form["periodo"].strip(),
                id
            )
            if not all(dados[:-1]):
                flash("Preencha todos os campos.")
                return redirect(url_for("editar", id=id))
            conexao.execute("""
                UPDATE alunos
                SET nome=?, cpf=?, email=?, telefone=?, curso=?, periodo=?
                WHERE id=?
            """, dados)
            flash("Cadastro atualizado com sucesso!")
            return redirect(url_for("inicio"))

    return render_template("editar.html", aluno=aluno)

@app.route("/excluir/<int:id>", methods=["POST"])
def excluir(id):
    with conectar() as conexao:
        conexao.execute("DELETE FROM alunos WHERE id = ?", (id,))
    flash("Aluno excluído.")
    return redirect(url_for("inicio"))

if __name__ == "__main__":
    criar_tabela()
    app.run(debug=True)

# Sistema Acadêmico — CRUD de Alunos

Projeto acadêmico de um sistema web para cadastro e gerenciamento de alunos de uma instituição de ensino.

Desenvolvido com **Python**, **Flask**, **SQLite**, **HTML** e **CSS**.

## Funcionalidades

- **Create:** cadastrar aluno.
- **Read:** visualizar a lista de alunos cadastrados.
- **Update:** editar os dados de um aluno.
- **Delete:** excluir um aluno com confirmação.

## Campos do cadastro

1. Nome completo
2. CPF
3. E-mail
4. Telefone
5. Curso
6. Período

## Tecnologias utilizadas

- Python
- Flask
- SQLite
- HTML
- CSS

## Como executar o projeto

1. Instale o Python no computador.
2. Abra o terminal dentro da pasta do projeto.
3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Inicie o sistema:

   ```bash
   python app.py
   ```

5. Abra o navegador no endereço:

   `http://127.0.0.1:5000`

O arquivo do banco de dados (`alunos.db`) é criado automaticamente quando o sistema é iniciado.

## Estrutura de pastas

```text
Sistema-Academico-UNIPAM/
├── static/
│   └── style.css
├── templates/
│   ├── editar.html
│   └── index.html
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

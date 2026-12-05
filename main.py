import sqlite3

conexao = sqlite3.connect("banco-de-dados.db")
conexao.execute("PRAGMA foreign_keys = ON")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS contatos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL,
    telefone TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS categorias (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS contato_categorias (
    contato_id INTEGER NOT NULL,
    categoria_id INTEGER NOT NULL,
    PRIMARY KEY (contato_id, categoria_id),
    FOREIGN KEY (contato_id) REFERENCES contatos(id),
    FOREIGN KEY (categoria_id) REFERENCES categorias(id)
)
""")

while True:
    print("\n---------- Lista de contatos ----------")
    print("1. Adicionar contato")
    print("2. Listar contatos")
    print("3. Deletar contato")
    print("4. Adicionar categoria")
    print("5. Listar categorias")
    print("6. Deletar categoria")
    print("7. Adicionar contato a categoria")
    print("8. Sair")

    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        nome = input("Digite o nome do contato: ")
        email = input("Digite o email do contato: ")
        telefone = input("Digite o telefone do contato: ")

        cursor.execute(
            "INSERT INTO contatos (nome, email, telefone) VALUES (?, ?, ?)",
            (nome, email, telefone),
        )
        conexao.commit()
        print("Contato adicionado com sucesso!")

    elif escolha == "2":
        cursor.execute("SELECT id, nome, email, telefone FROM contatos")
        contatos = cursor.fetchall()

        if contatos:
            for contato in contatos:
                print(
                    f"ID: {contato[0]}, Nome: {contato[1]}, "
                    f"Email: {contato[2]}, Telefone: {contato[3]}"
                )
        else:
            print("Nenhum contato cadastrado.")

    elif escolha == "3":
        try:
            contato_id = int(input("ID do contato que deseja deletar: "))

            cursor.execute(
                "DELETE FROM contato_categorias WHERE contato_id = ?",
                (contato_id,),
            )
            cursor.execute(
                "DELETE FROM contatos WHERE id = ?",
                (contato_id,),
            )
            conexao.commit()

            if cursor.rowcount > 0:
                print("Contato deletado com sucesso!")
            else:
                print("Não foi encontrado contato com esse ID.")
        except ValueError:
            print("Digite um ID numérico.")

    elif escolha == "4":
        nome_categoria = input("Digite o nome da categoria: ")

        cursor.execute(
            "INSERT INTO categorias (nome) VALUES (?)",
            (nome_categoria,),
        )
        conexao.commit()
        print("Categoria adicionada com sucesso!")

    elif escolha == "5":
        cursor.execute("SELECT id, nome FROM categorias")
        categorias = cursor.fetchall()

        if categorias:
            for categoria in categorias:
                print(f"ID: {categoria[0]}, Nome: {categoria[1]}")
        else:
            print("Nenhuma categoria cadastrada.")

    elif escolha == "6":
        try:
            categoria_id = int(input("ID da categoria que deseja deletar: "))

            cursor.execute(
                "DELETE FROM contato_categorias WHERE categoria_id = ?",
                (categoria_id,),
            )
            cursor.execute(
                "DELETE FROM categorias WHERE id = ?",
                (categoria_id,),
            )
            categoria_deletada = cursor.rowcount
            conexao.commit()

            if categoria_deletada > 0:
                print("Categoria deletada com sucesso!")
            else:
                print("Não foi encontrada categoria com esse ID.")
        except ValueError:
            print("Digite um ID numérico.")

    elif escolha == "7":
        cursor.execute("SELECT id, nome FROM contatos")
        contatos = cursor.fetchall()
        cursor.execute("SELECT id, nome FROM categorias")
        categorias = cursor.fetchall()

        if not contatos or not categorias:
            print("Cadastre pelo menos um contato e uma categoria primeiro.")
            continue

        print("\nContatos:")
        for contato in contatos:
            print(f"ID: {contato[0]}, Nome: {contato[1]}")

        print("\nCategorias:")
        for categoria in categorias:
            print(f"ID: {categoria[0]}, Nome: {categoria[1]}")

        try:
            contato_id = int(input("ID do contato: "))
            categoria_id = int(input("ID da categoria: "))

            cursor.execute(
                """
                INSERT INTO contato_categorias (contato_id, categoria_id)
                VALUES (?, ?)
                """,
                (contato_id, categoria_id),
            )
            conexao.commit()
            print("Contato associado à categoria!")
        except ValueError:
            print("Digite IDs numéricos.")
        except sqlite3.IntegrityError:
            print("Associação inválida ou já existente.")

    elif escolha == "8":
        print("Saindo do programa...")
        break

    else:
        print("Opção inválida!")

conexao.close()

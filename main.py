from biblioteca import Biblioteca


def main():
    bib = Biblioteca()

    while True:
        print("\n=== Sistema de Biblioteca Acadêmica ===")
        print("1. Cadastrar livro")
        print("2. Cadastrar usuário")
        print("3. Emprestar livro")
        print("4. Devolver livro")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            isbn = input("ISBN: ")
            titulo = input("Título: ")
            autor = input("Autor: ")
            quantidade = int(input("Quantidade: "))
            print(bib.cadastrar_livro(isbn, titulo, autor, quantidade))

        elif opcao == "2":
            identificador = input("Identificador: ")
            nome = input("Nome: ")
            limite = int(input("Limite de empréstimos: "))
            print(bib.cadastrar_usuario(identificador, nome, limite))

        elif opcao == "3":
            identificador = input("Identificador do usuário: ")
            isbn = input("ISBN do livro: ")
            print(bib.emprestar_livro(identificador, isbn))

        elif opcao == "4":
            identificador = input("Identificador do usuário: ")
            isbn = input("ISBN do livro: ")
            print(bib.devolver_livro(identificador, isbn))

        elif opcao == "5":
            print("Saindo...")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()

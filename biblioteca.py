class Livro:
    def __init__(self, isbn, titulo, autor, quantidade):
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.quantidade = quantidade
        self.quantidade_disponivel = quantidade

    def esta_disponivel(self):
        return self.quantidade_disponivel > 0

    def emprestar(self):
        if self.esta_disponivel():
            self.quantidade_disponivel -= 1
            return True
        return False

    def devolver(self):
        if self.quantidade_disponivel < self.quantidade:
            self.quantidade_disponivel += 1
            return True
        return False


class Usuario:
    def __init__(self, identificador, nome, limite_emprestimos):
        self.identificador = identificador
        self.nome = nome
        self.limite_emprestimos = limite_emprestimos
        self.emprestimos_ativos = []

    def pode_emprestar(self):
        return len(self.emprestimos_ativos) < self.limite_emprestimos

    def adicionar_emprestimo(self, emprestimo):
        if self.pode_emprestar():
            self.emprestimos_ativos.append(emprestimo)
            return True
        return False

    def remover_emprestimo(self, emprestimo):
        if emprestimo in self.emprestimos_ativos:
            self.emprestimos_ativos.remove(emprestimo)
            return True
        return False


class Emprestimo:
    def __init__(self, usuario, livro):
        self.usuario = usuario
        self.livro = livro
        self.ativo = True

    def encerrar(self):
        self.ativo = False


class Biblioteca:
    def __init__(self):
        self.livros = {}
        self.usuarios = {}
        self.emprestimos = []

    def cadastrar_livro(self, isbn, titulo, autor, quantidade):
        if isbn in self.livros:
            return "Livro já cadastrado."
        self.livros[isbn] = Livro(isbn, titulo, autor, quantidade)
        return "Livro cadastrado com sucesso."

    def cadastrar_usuario(self, identificador, nome, limite_emprestimos):
        if identificador in self.usuarios:
            return "Usuário já cadastrado."
        self.usuarios[identificador] = Usuario(identificador, nome, limite_emprestimos)
        return "Usuário cadastrado com sucesso."

    def emprestar_livro(self, identificador_usuario, isbn_livro):
        if identificador_usuario not in self.usuarios:
            return "Usuário não encontrado."
        if isbn_livro not in self.livros:
            return "Livro não encontrado."

        usuario = self.usuarios[identificador_usuario]
        livro = self.livros[isbn_livro]

        if not livro.esta_disponivel():
            return "Livro indisponível."
        if not usuario.pode_emprestar():
            return "Usuário atingiu o limite de empréstimos."

        livro.emprestar()
        emprestimo = Emprestimo(usuario, livro)
        usuario.adicionar_emprestimo(emprestimo)
        self.emprestimos.append(emprestimo)
        return "Empréstimo realizado com sucesso."

    def devolver_livro(self, identificador_usuario, isbn_livro):
        for emprestimo in self.emprestimos:
            if (emprestimo.usuario.identificador == identificador_usuario
                    and emprestimo.livro.isbn == isbn_livro
                    and emprestimo.ativo):
                emprestimo.encerrar()
                emprestimo.livro.devolver()
                emprestimo.usuario.remover_emprestimo(emprestimo)
                return "Livro devolvido com sucesso."
        return "Empréstimo ativo não encontrado."

import unittest
from biblioteca import Biblioteca


class TestRequisitoRF01Emprestimo(unittest.TestCase):
    """RF01: O sistema deve permitir o empréstimo de livros disponíveis."""

    def setUp(self):
        self.bib = Biblioteca()
        self.bib.cadastrar_livro("001", "Python Basics", "John Doe", 2)
        self.bib.cadastrar_usuario("U1", "Maria", 2)

    def test_emprestimo_livro_disponivel_retorna_sucesso(self):
        resultado = self.bib.emprestar_livro("U1", "001")
        self.assertEqual(resultado, "Empréstimo realizado com sucesso.")

    def test_emprestimo_atualiza_quantidade_disponivel(self):
        self.bib.emprestar_livro("U1", "001")
        livro = self.bib.livros["001"]
        self.assertEqual(livro.quantidade_disponivel, 1)

    def test_emprestimo_registra_emprestimo_ativo_no_usuario(self):
        self.bib.emprestar_livro("U1", "001")
        usuario = self.bib.usuarios["U1"]
        self.assertEqual(len(usuario.emprestimos_ativos), 1)

    def test_emprestimo_bloqueado_quando_livro_indisponivel(self):
        self.bib.cadastrar_usuario("U2", "Carlos", 2)
        self.bib.emprestar_livro("U1", "001")
        self.bib.emprestar_livro("U2", "001")

        resultado = self.bib.emprestar_livro("U1", "001")
        self.assertEqual(resultado, "Livro indisponível.")

    def test_emprestimo_bloqueado_quando_usuario_no_limite(self):
        self.bib.cadastrar_livro("002", "Java Advanced", "Jane Smith", 3)
        self.bib.emprestar_livro("U1", "001")
        self.bib.emprestar_livro("U1", "002")

        resultado = self.bib.emprestar_livro("U1", "001")
        self.assertEqual(resultado, "Usuário atingiu o limite de empréstimos.")

    def test_emprestimo_usuario_nao_cadastrado(self):
        resultado = self.bib.emprestar_livro("U99", "001")
        self.assertEqual(resultado, "Usuário não encontrado.")

    def test_emprestimo_livro_nao_cadastrado(self):
        resultado = self.bib.emprestar_livro("U1", "999")
        self.assertEqual(resultado, "Livro não encontrado.")


class TestRequisitoRF02Devolucao(unittest.TestCase):
    """RF02: O sistema deve permitir a devolução de livros emprestados."""

    def setUp(self):
        self.bib = Biblioteca()
        self.bib.cadastrar_livro("001", "Python Basics", "John Doe", 2)
        self.bib.cadastrar_usuario("U1", "Maria", 2)
        self.bib.emprestar_livro("U1", "001")

    def test_devolucao_retorna_sucesso(self):
        resultado = self.bib.devolver_livro("U1", "001")
        self.assertEqual(resultado, "Livro devolvido com sucesso.")

    def test_devolucao_restaura_quantidade_disponivel(self):
        self.bib.devolver_livro("U1", "001")
        livro = self.bib.livros["001"]
        self.assertEqual(livro.quantidade_disponivel, 2)

    def test_devolucao_remove_emprestimo_ativo_do_usuario(self):
        self.bib.devolver_livro("U1", "001")
        usuario = self.bib.usuarios["U1"]
        self.assertEqual(len(usuario.emprestimos_ativos), 0)

    def test_devolucao_encerra_emprestimo(self):
        self.bib.devolver_livro("U1", "001")
        emprestimo = self.bib.emprestimos[0]
        self.assertFalse(emprestimo.ativo)

    def test_devolucao_emprestimo_inexistente(self):
        resultado = self.bib.devolver_livro("U2", "001")
        self.assertEqual(resultado, "Empréstimo ativo não encontrado.")


if __name__ == "__main__":
    unittest.main()

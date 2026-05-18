import unittest
from biblioteca import Biblioteca


class TestComponenteEmprestimo(unittest.TestCase):

    def setUp(self):
        self.bib = Biblioteca()
        self.bib.cadastrar_livro("001", "Python Basics", "John Doe", 2)
        self.bib.cadastrar_usuario("U1", "Maria", 2)

    def test_emprestimo_integra_livro_usuario_e_emprestimo(self):
        resultado = self.bib.emprestar_livro("U1", "001")
        self.assertEqual(resultado, "Empréstimo realizado com sucesso.")

        livro = self.bib.livros["001"]
        self.assertEqual(livro.quantidade_disponivel, 1)
        self.assertTrue(livro.esta_disponivel())

        usuario = self.bib.usuarios["U1"]
        self.assertEqual(len(usuario.emprestimos_ativos), 1)

        self.assertEqual(len(self.bib.emprestimos), 1)
        emprestimo = self.bib.emprestimos[0]
        self.assertTrue(emprestimo.ativo)

    def test_devolucao_integra_encerramento_emprestimo_e_restauracao_livro(self):
        self.bib.emprestar_livro("U1", "001")

        resultado = self.bib.devolver_livro("U1", "001")
        self.assertEqual(resultado, "Livro devolvido com sucesso.")

        livro = self.bib.livros["001"]
        self.assertEqual(livro.quantidade_disponivel, 2)

        usuario = self.bib.usuarios["U1"]
        self.assertEqual(len(usuario.emprestimos_ativos), 0)

        emprestimo = self.bib.emprestimos[0]
        self.assertFalse(emprestimo.ativo)

    def test_emprestimo_bloqueado_quando_livro_indisponivel(self):
        self.bib.cadastrar_usuario("U2", "Carlos", 2)

        self.bib.emprestar_livro("U1", "001")
        self.bib.emprestar_livro("U2", "001")

        resultado = self.bib.emprestar_livro("U1", "001")
        self.assertEqual(resultado, "Livro indisponível.")

    def test_emprestimo_bloqueado_quando_usuario_atinge_limite(self):
        self.bib.cadastrar_livro("002", "Java Advanced", "Jane Smith", 3)

        self.bib.emprestar_livro("U1", "001")
        self.bib.emprestar_livro("U1", "002")

        resultado = self.bib.emprestar_livro("U1", "001")
        self.assertEqual(resultado, "Usuário atingiu o limite de empréstimos.")


if __name__ == "__main__":
    unittest.main()

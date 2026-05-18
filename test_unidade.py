import unittest
from biblioteca import Livro, Usuario, Emprestimo


class TestLivro(unittest.TestCase):

    def test_livro_inicia_com_quantidade_disponivel_correta(self):
        livro = Livro("001", "Python Basics", "John Doe", 3)
        self.assertEqual(livro.quantidade_disponivel, 3)

    def test_livro_disponivel_quando_ha_exemplares(self):
        livro = Livro("001", "Python Basics", "John Doe", 2)
        self.assertTrue(livro.esta_disponivel())

    def test_livro_indisponivel_quando_sem_exemplares(self):
        livro = Livro("001", "Python Basics", "John Doe", 1)
        livro.emprestar()
        self.assertFalse(livro.esta_disponivel())

    def test_emprestar_reduz_quantidade_disponivel(self):
        livro = Livro("001", "Python Basics", "John Doe", 3)
        livro.emprestar()
        self.assertEqual(livro.quantidade_disponivel, 2)

    def test_devolver_aumenta_quantidade_disponivel(self):
        livro = Livro("001", "Python Basics", "John Doe", 3)
        livro.emprestar()
        livro.devolver()
        self.assertEqual(livro.quantidade_disponivel, 3)


class TestUsuario(unittest.TestCase):

    def test_usuario_pode_emprestar_dentro_do_limite(self):
        usuario = Usuario("U1", "Maria", 2)
        self.assertTrue(usuario.pode_emprestar())

    def test_usuario_nao_pode_emprestar_atingiu_limite(self):
        usuario = Usuario("U1", "Maria", 1)
        livro = Livro("001", "Python Basics", "John Doe", 2)
        emprestimo = Emprestimo(usuario, livro)
        usuario.adicionar_emprestimo(emprestimo)
        self.assertFalse(usuario.pode_emprestar())

    def test_adicionar_emprestimo_registra_corretamente(self):
        usuario = Usuario("U1", "Maria", 3)
        livro = Livro("001", "Python Basics", "John Doe", 2)
        emprestimo = Emprestimo(usuario, livro)
        usuario.adicionar_emprestimo(emprestimo)
        self.assertEqual(len(usuario.emprestimos_ativos), 1)
        self.assertIn(emprestimo, usuario.emprestimos_ativos)

    def test_remover_emprestimo_atualiza_registro(self):
        usuario = Usuario("U1", "Maria", 3)
        livro = Livro("001", "Python Basics", "John Doe", 2)
        emprestimo = Emprestimo(usuario, livro)
        usuario.adicionar_emprestimo(emprestimo)
        usuario.remover_emprestimo(emprestimo)
        self.assertEqual(len(usuario.emprestimos_ativos), 0)


if __name__ == "__main__":
    unittest.main()

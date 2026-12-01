import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from dominio.entidade import Entidade


def criar(**kw):
    base = dict(nome="Teste", vida_maxima=100, velocidade=200, x=0, y=0)
    base.update(kw)
    return Entidade(**base)


class TestVida(unittest.TestCase):
    def test_comeca_com_vida_cheia_e_viva(self):
        e = criar()
        self.assertEqual(e.vida, 100)
        self.assertTrue(e.esta_vivo())

    def test_receber_dano_reduz_vida(self):
        e = criar()
        self.assertEqual(e.receber_dano(30), 30)
        self.assertEqual(e.vida, 70)

    def test_vida_nao_fica_negativa_e_morre(self):
        e = criar()
        self.assertEqual(e.receber_dano(500), 100)
        self.assertEqual(e.vida, 0)
        self.assertFalse(e.esta_vivo())

    def test_dano_negativo_invalido(self):
        with self.assertRaises(ValueError):
            criar().receber_dano(-1)

    def test_curar_respeita_maximo(self):
        e = criar()
        e.receber_dano(20)
        self.assertEqual(e.curar(50), 20)
        self.assertEqual(e.vida, 100)


class TestMovimento(unittest.TestCase):
    def test_mover_direita_usa_dt(self):
        e = criar()
        e.mover((1, 0), 0.5)
        self.assertAlmostEqual(e.x, 100)
        self.assertAlmostEqual(e.y, 0)

    def test_mover_cima_diminui_y(self):
        e = criar(y=300)
        e.mover((0, -1), 1)
        self.assertAlmostEqual(e.y, 100)

    def test_diagonal_nao_e_mais_rapida(self):
        e = criar()
        e.mover((1, 1), 1)
        self.assertAlmostEqual(math.hypot(e.x, e.y), 200)

    def test_direcao_zero_nao_move(self):
        e = criar(x=10, y=10)
        e.mover((0, 0), 1)
        self.assertEqual(e.posicao, (10, 10))

    def test_mesmo_resultado_independente_do_fps(self):
        a, b = criar(), criar()
        a.mover((1, 0), 1.0)
        for _ in range(60):
            b.mover((1, 0), 1 / 60)
        self.assertAlmostEqual(a.x, b.x)


class TestGeometria(unittest.TestCase):
    def test_rect_e_centro(self):
        e = criar(x=10, y=20, largura=40, altura=60)
        self.assertEqual(e.rect, (10, 20, 40, 60))
        self.assertEqual(e.centro, (30, 50))

    def test_setter_de_posicao(self):
        e = criar()
        e.posicao = (5, 7)
        self.assertEqual((e.x, e.y), (5, 7))


class TestValidacao(unittest.TestCase):
    def test_parametros_invalidos(self):
        with self.assertRaises(ValueError):
            criar(vida_maxima=0)
        with self.assertRaises(ValueError):
            criar(velocidade=-1)
        with self.assertRaises(ValueError):
            criar(largura=0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
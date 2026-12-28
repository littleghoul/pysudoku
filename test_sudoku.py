"""Pruebas de independencia entre el registro y el estado de las celdas."""
import unittest

from sudoku import Logger, Tablero


class TestLogger(unittest.TestCase):
    """El destino y la visibilidad del registro no cambian las pistas."""

    def test_asignacion_deducida(self):
        """Una deducción se registra sin convertirla en una pista original."""
        mensajes = []
        celda = Tablero().celdas[0]
        celda.posible = [1, 2]
        celda.quitar(1, logger=Logger(salida=mensajes.append))
        self.assertEqual(celda.valor, 2)
        self.assertIs(celda.original, False)
        self.assertTrue(any("Asignando 2" in texto for texto in mensajes))

    def test_silencio(self):
        """El modo silencioso conserva la salida elegida al reactivarse."""
        mensajes = []
        logger = Logger(verbose=False, salida=mensajes.append)
        logger.print("oculto")
        logger.makeverbose()
        logger.print("visible")
        logger.makesilent()
        logger.print("oculto")
        self.assertEqual(mensajes, ["visible"])

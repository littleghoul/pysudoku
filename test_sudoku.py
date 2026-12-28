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

    def test_salida_recibe_un_mensaje(self):
        """La salida recibe un solo texto, incluso al imprimir varios valores."""
        mensajes = []
        logger = Logger(salida=mensajes.append)
        logger.print("Completo:", False)
        logger.print("fila", 3, sep="=", end="!")
        self.assertEqual(mensajes, ["Completo: False", "fila=3!"])

    def test_fallo_de_salida(self):
        """Un error al registrar no interrumpe la propagación del valor."""
        def fallar(_mensaje):
            raise OSError("sin espacio")

        tablero = Tablero()
        logger = Logger(salida=fallar)
        with self.assertLogs("sudoku", level="WARNING"):
            self.assertTrue(tablero.celdas[0].setvalor(1, logger=logger))
        self.assertNotIn(1, tablero.celdas[1].posible)
        self.assertNotIn(1, tablero.celdas[9].posible)
        self.assertNotIn(1, tablero.celdas[10].posible)

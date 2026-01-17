import unittest
from app.funciones import (
    añadir_jugador,
    eliminar_jugador,
    modificar_jugador,
    buscar_jugador,
    ordenar_plantilla_por_dorsal,
    estadisticas_por_posicion
)


class TestFuncionesPlantilla(unittest.TestCase):

    def setUp(self):
        self.plantilla = [
            {
                "nombre": "Pablo",
                "edad": 34,
                "dorsal": 5,
                "posicion": "Centrocampista",
                "nacionalidad": "España",
            },
            {
                "nombre": "Pepe",
                "edad": 30,
                "dorsal": 1,
                "posicion": "Portero",
                "nacionalidad": "España",
            }
        ]

    # ------------------------
    # añadir_jugador
    # ------------------------
    def test_añadir_jugador(self):
        jugador = {
            "nombre": "Luis",
            "edad": 22,
            "dorsal": 2,
            "posicion": "Defensa",
            "nacionalidad": "España",
        }
        añadir_jugador(self.plantilla, jugador)

        self.assertEqual(len(self.plantilla), 3)

        dorsales = [j["dorsal"] for j in self.plantilla]
        self.assertIn(2, dorsales)
        self.assertEqual(dorsales, sorted(dorsales))

    # ------------------------
    # eliminar_jugador
    # ------------------------
    def test_eliminar_jugador_existente(self):
        resultado = eliminar_jugador(self.plantilla, 5)
        self.assertTrue(resultado)
        self.assertEqual(len(self.plantilla), 1)

    def test_eliminar_jugador_inexistente(self):
        resultado = eliminar_jugador(self.plantilla, 99)
        self.assertFalse(resultado)
        self.assertEqual(len(self.plantilla), 2)

    # ------------------------
    # buscar_jugador
    # ------------------------
    def test_buscar_jugador_existente(self):
        jugador = buscar_jugador(self.plantilla, 1)
        self.assertIsNotNone(jugador)
        self.assertEqual(jugador["nombre"], "Pepe")

    def test_buscar_jugador_inexistente(self):
        jugador = buscar_jugador(self.plantilla, 99)
        self.assertIsNone(jugador)

    # ------------------------
    # modificar_jugador
    # ------------------------
    def test_modificar_jugador(self):
        nuevo = {
            "nombre": "Pablo",
            "edad": 34,
            "dorsal": 5,
            "posicion": "Delantero",
            "nacionalidad": "España",
        }
        resultado = modificar_jugador(self.plantilla, 5, nuevo)
        self.assertTrue(resultado)

        jugador = buscar_jugador(self.plantilla, 5)
        self.assertEqual(jugador["posicion"], "Delantero")

    # ------------------------
    # ordenar_plantilla_por_dorsal
    # ------------------------
    def test_ordenar_plantilla_por_dorsal(self):
        ordenada = ordenar_plantilla_por_dorsal(self.plantilla)
        dorsales = [j["dorsal"] for j in ordenada]

        self.assertEqual(dorsales, sorted(dorsales))

    # ------------------------
    # estadisticas_por_posicion
    # ------------------------
    def test_estadisticas_por_posicion(self):
        stats = estadisticas_por_posicion(self.plantilla)

        self.assertEqual(stats["Portero"], 1)
        self.assertEqual(stats["Centrocampista"], 1)
        self.assertEqual(stats["Defensa"], 0)
        self.assertEqual(stats["Delantero"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

# -*- coding: utf-8 -*-
import unittest
from top_descripciones import top_3_por_largo_descripcion

class TestTopDescripciones(unittest.TestCase):
    def test_lista_vacia(self):
        self.assertEqual(top_3_por_largo_descripcion([]), [])

    def test_menos_de_tres(self):
        data = [{"id": 1, "descripcion": "a"}, {"id": 2, "descripcion": "bbb"}]
        res = top_3_por_largo_descripcion(data)
        self.assertEqual([e["id"] for e in res], [2, 1])

    def test_exactamente_tres(self):
        data = [
            {"id": 1, "descripcion": "uno"},
            {"id": 2, "descripcion": "dosdos"},
            {"id": 3, "descripcion": "tres"},
        ]
        res = top_3_por_largo_descripcion(data)
        self.assertEqual([e["id"] for e in res], [2, 3, 1])

    def test_mas_de_tres(self):
        data = [
            {"id": 1, "descripcion": "aaa"},
            {"id": 2, "descripcion": "aaaaa"},
            {"id": 3, "descripcion": ""},
            {"id": 4, "descripcion": "bb"},
            {"id": 5, "descripcion": "xxxxxxxx"},
        ]
        res = top_3_por_largo_descripcion(data)
        self.assertEqual([e["id"] for e in res], [5, 2, 1])

    def test_campos_faltantes(self):
        data = [
            {"id": 1},  # sin 'descripcion' -> largo 0
            {"id": 2, "descripcion": None},  # None -> 0
            {"id": 3, "descripcion": "abc"},
        ]
        res = top_3_por_largo_descripcion(data)
        self.assertEqual([e["id"] for e in res], [3, 1, 2])

    def test_no_modifica_lista_original(self):
        data = [{"id": 1, "descripcion": "a"}, {"id": 2, "descripcion": "bbb"}]
        copia = list(data)
        _ = top_3_por_largo_descripcion(data)
        self.assertEqual(data, copia)

if __name__ == "__main__":
    unittest.main()

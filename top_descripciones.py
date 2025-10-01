# -*- coding: utf-8 -*-
"""
Módulo: top_descripciones.py

Provee la función `top_3_por_largo_descripcion` que recibe una lista de entidades
(dictionaries con al menos la clave 'descripcion') y devuelve las 3 entidades
con descripciones más largas, ordenadas de mayor a menor.

Se toleran entidades sin la clave 'descripcion' (se asume longitud 0).
"""

from typing import List, Dict

def top_3_por_largo_descripcion(entidades: List[Dict]) -> List[Dict]:
    """
    Devuelve las 3 entidades con descripciones más largas (descendente).

    Reglas:
      - Si la lista es vacía, devuelve [].
      - Si hay menos de 3, devuelve tantas como existan.
      - Si falta la clave 'descripcion' o es None, se considera longitud 0.
      - No modifica la lista original.

    Ejemplos:
    >>> top_3_por_largo_descripcion([])
    []
    >>> data = [
    ...   {"id": 1, "descripcion": "aaa"},
    ...   {"id": 2, "descripcion": "aaaaa"},
    ...   {"id": 3, "descripcion": ""},
    ...   {"id": 4, "descripcion": "bb"},
    ... ]
    >>> [e["id"] for e in top_3_por_largo_descripcion(data)]
    [2, 1, 4]
    """
    # Función segura para obtener longitud de la descripción
    def largo(e: Dict) -> int:
        desc = e.get("descripcion")
        if desc is None:
            return 0
        # Aseguramos que sea str (por si llega un número u otro tipo)
        return len(str(desc))

    # Ordenamos por largo descendente y conservamos el orden estable
    ordenadas = sorted(entidades, key=largo, reverse=True)

    # Retornamos máximo 3
    return ordenadas[:3]

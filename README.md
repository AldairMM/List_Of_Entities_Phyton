# 📌 Tarea 2 – Entidades con descripciones más largas

Este proyecto implementa una función en **Python** que toma una lista de entidades y devuelve las **3 entidades con las descripciones más largas**, ordenadas de mayor a menor.

---

## 📖 Descripción

- Cada entidad es representada como un diccionario con al menos la clave `descripcion`.
- La función devuelve una lista de hasta 3 entidades, ordenadas según la longitud de su descripción.
- Se contemplan los siguientes casos:
  - ✅ Lista vacía → devuelve `[]`.
  - ✅ Menos de 3 entidades → devuelve solo las existentes.
  - ✅ Si falta la clave `descripcion` o es `None`, se considera longitud `0`.

---

## 📂 Archivos del proyecto

```
top_descripciones.py       # Implementación de la función
test_top_descripciones.py  # Pruebas unitarias con unittest
README.md                  # Este archivo
```

---

## ⚙️ Requisitos

- Python 3.8 o superior  
- No se requieren librerías externas (usa únicamente módulos estándar de Python).

---

## 🚀 Uso de la función

Ejemplo básico en Python:

```python
from top_descripciones import top_3_por_largo_descripcion

entidades = [
    {"id": 1, "descripcion": "Texto corto"},
    {"id": 2, "descripcion": "Esta es una descripción bastante larga"},
    {"id": 3, "descripcion": "Mediana"},
    {"id": 4, "descripcion": ""},
]

resultado = top_3_por_largo_descripcion(entidades)
print([e["id"] for e in resultado])
# Salida esperada: [2, 3, 1]
```

---

## 🧪 Ejecución de pruebas

El archivo `test_top_descripciones.py` contiene pruebas unitarias para verificar el correcto funcionamiento.

Para ejecutarlas:

```bash
python -m unittest test_top_descripciones.py
```

Salida esperada:

```
......
----------------------------------------------------------------------
Ran 6 tests in 0.001s

OK
```

---

## ✨ Autor
**Aldair Medina** – Programador Jr.

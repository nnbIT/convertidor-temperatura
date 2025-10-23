# convertidor-temperatura
Proyecto en python de conversión de temperatura, el programa inicia con una breve explicación y luego solicita al usuario ingresar una temperatura y seleccionar el tipo de conversión. Solo realiza una conversión a la vez y permite corregir tanto la temperatura como el tipo de conversión si es necesario.

# 🌡️ Convertidor de Temperatura — Python Proyecto

Este programa convierte temperatura entre **Celsius (°C)**, **Fahrenheit (°F)**, and **Kelvin (K)**.
Demuestra un programa solido y fortalecimiento de habilidades: **modularization**, **input validation** y **error handling**.

---

## 🧩 Descripcion
El programa permite al usuario:
1. Ingresar el valor de la temperature.
2. Escoger el tipo de conversion (1–6 opciones).
3. Modificar los datos antes de realizar la conversion, es OPCIONAL.
4. Ver el resultado de la operacion con la temperatura incial.

---

## 🔍 Conversion Options
| Opcion | Origen | Destino |
|:------:|:-----|:--|
| 1 | °C | °F |
| 2 | °C | K |
| 3 | °F | °C |
| 4 | °F | K |
| 5 | K | °C |
| 6 | K | °F |

---

## 🧠 Principales Caracteristicas
- Validación de entrada atraves de la funcion `verificar_numero()`
- Diseño Modular con funciones independientes:
  - `conversiones()` → Conversion de temperatura
  - `verificacion_manual()` → Permite al usuario modificar temperatura o tipo de Temperatura
  - `verificar_numero()` → Verifica que el numero sea valido
- Codigo limpio y permite reutilizable
- Interfaz basica y amigable

---

## 💻 Ejemplo
Ingrese la temperatura: 25
Seleccione la conversión (1–6): 1
Usted escogió la opción 1 y la temperatura 25.0
Resultado: 25.0°C equivalen a 77.0°F

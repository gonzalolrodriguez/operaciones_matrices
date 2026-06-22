# Suma y Multiplicación de Matrices — 3 versiones

## Estructura de archivos

```
version1_cliente/
    index.html          ← Todo en el navegador, sin servidor

version2_nodejs/
    server.js           ← Servidor Node.js
    index.html          ← Cliente HTML que llama al servidor

version3_python/
    server.py           ← Servidor Python
    index.html          ← Cliente HTML que llama al servidor
```

---

## Versión 1 — Solo cliente (JavaScript puro)

No necesita servidor.
Solo abrir `index.html` en el navegador (doble clic).

---

## Versión 2 — Cliente + Servidor Node.js

Requisito: tener Node.js instalado.

1. Abrir una terminal en la carpeta `version2_nodejs/`
2. Ejecutar:
   ```
   node server.js
   ```
3. Abrir en el navegador: http://localhost:3000

---

## Versión 3 — Cliente + Servidor Python

Requisito: tener Python 3 instalado (sin librerías externas).

1. Abrir una terminal en la carpeta `version3_python/`
2. Ejecutar:
   ```
   python server.py
   ```
   (En algunos sistemas puede ser `python3 server.py`)
3. Abrir en el navegador: http://localhost:3000

---

## Cómo funciona cada versión

| Característica       | V1 Cliente | V2 Node.js | V3 Python |
|----------------------|-----------|------------|-----------|
| ¿Dónde calcula?      | Navegador | Servidor   | Servidor  |
| ¿Necesita servidor?  | No        | Sí         | Sí        |
| ¿Qué valida el cliente? | Todo   | Campos vacíos/no numéricos | Igual |
| ¿Qué valida el servidor? | —     | Dimensiones para multiplicar | Igual |
| Comunicación         | —         | fetch() POST JSON | Igual |

---

## Flujo del usuario (los 3 pasos)

1. **Paso 1**: Elegir filas y columnas → se dibujan las tablas vacías
2. **Paso 2**: Completar los valores (se valida que sean números)
3. **Paso 3**: Hacer clic en Sumar o Multiplicar → aparece la matriz resultado

# Auditoría de inventario - Problema 3

## Descripción
Programa en Python que, a partir de una matriz de inventario (código, nombre, stock actual, stock mínimo), calcula la cantidad exacta a pedir para cada artículo.

## Lógica
- Si stock actual < stock mínimo → pedir = mínimo - actual.
- Si stock actual >= stock mínimo → pedir = 0.

## Ejemplo de salida
=== LISTA DE PEDIDOS GENERADA ===
Artículo: Mouse -> Cantidad a pedir: 5
Artículo: Monitor -> Cantidad a pedir: 3
...

## Cómo ejecutar
python problema3_inventario.py
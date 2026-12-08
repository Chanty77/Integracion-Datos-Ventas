# Integración de Datos de Ventas

## Descripción del proyecto

Este proyecto consiste en integrar información de ventas proveniente de distintas fuentes y formatos, utilizando Python y Pandas.

El objetivo es consolidar los datos de transacciones y el catálogo de productos en un único conjunto de datos, calcular el importe total de cada venta y exportar el resultado en formato Parquet.

## Tecnologías utilizadas

- Python 3
- Pandas
- OpenPyXL
- PyArrow
- CSV
- Excel (.xlsx)
- Parquet

## Estructura del proyecto

```text
Integracion-Datos-Ventas/
├── datos/
│   ├── transacciones.csv
│   └── productos.xlsx
├── notebooks/
├── resultados/
│   └── ventas_final.parquet
├── crear_excel.py
└── README.md
```

## Proceso realizado

1. Lectura de transacciones desde un archivo CSV.
2. Lectura del catálogo de productos desde un archivo Excel.
3. Conversión de la columna `fecha` al tipo datetime.
4. Validación de valores nulos en ambos conjuntos de datos.
5. Integración de las fuentes mediante `id_producto`.
6. Cálculo del importe total de cada venta:

   `total_venta = cantidad * precio_unitario`

7. Exportación del conjunto integrado a formato Parquet.
8. Verificación de la lectura del archivo Parquet generado.

## Resultado

Se obtuvo un conjunto de datos consolidado con:

- 8 registros.
- 6 columnas.
- Sin valores nulos.
- Información de transacciones y productos integrada.
- Importe total calculado para cada operación.

Archivo generado: `resultados/ventas_final.parquet`.

## Objetivo de aprendizaje

Aplicar técnicas de integración, transformación y almacenamiento de datos mediante Python y Pandas, simulando un proceso ETL (Extract, Transform, Load).

import pandas as pd

# Crear catálogo de productos
productos = pd.DataFrame({
    "id_producto": [101, 102, 103, 104, 105],
    "nombre_producto": [
        "Notebook",
        "Mouse",
        "Teclado",
        "Monitor",
        "Auriculares"
    ],
    "precio_unitario": [
        850000,
        18000,
        35000,
        320000,
        65000
    ]
})

# Exportar a Excel
productos.to_excel(
    "datos/productos.xlsx",
    index=False,
    engine="openpyxl"
)

print("Archivo productos.xlsx creado correctamente")
print(productos)

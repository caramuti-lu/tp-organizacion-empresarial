
import pandas as pd

datos = {
    "producto": ["Mouse", "Teclado", "Monitor"],
    "ventas": [10, 5, 8]
}

df = pd.DataFrame(datos)

ventas_totales = df["ventas"].sum()

print("Ventas totales:", ventas_totales)

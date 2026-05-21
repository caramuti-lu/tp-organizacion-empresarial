
# Análisis de ventas - Escenario B
# Tienda: Eudermy Estética y Belleza

import pandas as pd
import matplotlib.pyplot as plt

datos = {
    "producto": [
        "Crema Hialurónica con Niacinamida",
        "Sérum Centella Asiática",
        "Sérum Niacinamida y Tea Tree",
        "Sérum Hialurónico",
        "Contorno de Ojos Hialurónico",
        "Protector Solar",
        "Gel de Limpieza",
        "Espuma de Limpieza"
    ],
    "cantidad": [3, 3, 3, 3, 3, 3, 3, 3],
    "precio": [35000, 35000, 35000, 35000, 35000, 35000, 35000, 35000],
    "fecha": [
        "2024-01-05", "2024-01-15",
        "2024-02-10", "2024-02-20",
        "2024-03-05", "2024-03-15",
        "2024-04-01", "2024-04-20"
    ]
}

df = pd.DataFrame(datos)
df["total"] = df["cantidad"] * df["precio"]
df["fecha"] = pd.to_datetime(df["fecha"])
df["mes"] = df["fecha"].dt.to_period("M")

ventas_totales = df["total"].sum()
print(f"Ventas totales: ${ventas_totales:,}")

producto_mas_vendido = df.groupby("producto")["cantidad"].sum().idxmax()
print(f"Producto más vendido: {producto_mas_vendido}")

ventas_por_mes = df.groupby("mes")["total"].sum()
print("\nVentas por mes:")
print(ventas_por_mes)

plt.figure(figsize=(10, 5))
ventas_por_mes.plot(kind="bar", color="#B5AFA6")
plt.title("Evolución de Ventas - Eudermy Estética y Belleza")
plt.xlabel("Mes")
plt.ylabel("Total Vendido ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("resultados/grafico_ventas.png")
plt.show()
print("Gráfico guardado en resultados/grafico_ventas.png")

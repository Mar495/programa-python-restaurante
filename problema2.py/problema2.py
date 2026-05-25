# =========================================
# PROGRAMA: PROMOCIÓN MENÚ RESTAURANTE
# =========================================

# Matriz del menú
menu = [
    ["Hamburguesa", "Comida rápida", 18000],
    ["Pizza personal", "Comida rápida", 22000],
    ["Ensalada César", "Saludable", 16000],
    ["Jugo natural", "Bebidas", 8000],
    ["Limonada", "Bebidas", 7000],
    ["Pasta Alfredo", "Pastas", 25000]
]

# Variables de control
categoria_objetivo = "Comida rápida"
precio_minimo = 20000


# Función para calcular precio final
def calcular_precio_final(categoria, precio_base):

    if categoria == categoria_objetivo and precio_base > precio_minimo:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# Mostrar resultados
print("======== MENÚ DEL RESTAURANTE ========\n")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base: $", precio_base)
    print("Precio final: $", precio_final)
    print("-----------------------------------")

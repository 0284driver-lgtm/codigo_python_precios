#----------------------------------------------------------
# Fase 5 – Componente práctico - Prácticas Simuladas-------

# Estudiante: FRANCY ELENA RESTREPO FLOREZ----------------
# Grupo: Estudiante 213022_240 ----------------------------
# Programa: FUNDAMENTOS DE PROGRAMACION - 213022A_2201 ----
# Escuela: ECBTI ------------------------------------------
# Ingeniería Industrial -----------------------------------
# Código Fuente: Ejercicio práctico con apoyo de IA--------
# *********************************************************

# ---------------------------------------------------------
# FASE 5: "evaluacion final POA"
# ---------------------------------------------------------

# Matriz del menú
menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 42000],
    ["Ensalada Cesar", "Saludable", 18000],
    ["Sushi", "Gourmet", 55000],
    ["Pasta Alfredo", "Gourmet", 48000],
    ["Jugo Natural", "Bebidas", 12000]
]

# Categoría objetivo
categoria_objetivo = "Gourmet"

# Umbral mínimo para aplicar descuento
umbral_precio = 40000

# Función para calcular precio final
def calcular_precio_final(categoria, precio):
    
    # Verificar condiciones
    if categoria == categoria_objetivo and precio > umbral_precio:
        
        descuento = precio * 0.15
        precio_final = precio - descuento
        
    else:
        precio_final = precio

    return precio_final


# Mostrar resultados
print("===== MENÚ DEL RESTAURANTE =====\n")

for producto in menu:
    
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", round(precio_final))
    print("--------------------------------")
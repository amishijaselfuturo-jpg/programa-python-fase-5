
# Nombre del estudiante: (Nombres y apellidos)
# Grupo: (Numero de grupo)
# Programa: Fundamentos de programacion
# Codigo fuente: autoria propia

# PROBLEMA 2: PROMOCIONES DE UN RESTAURANTE


# 1. MATRIZ DE PRODUCTOS

MENU = [
    ["Cafe americano", "Bebidas", 7000],
    ["Limonada natural", "Bebidas", 9000],
    ["Ensalada Cesar", "Entradas", 18000],
    ["Hamburguesa especial", "Platos principales", 35000],
    ["Pasta Alfredo", "Platos principales", 28000],
    ["Pizza especial", "Platos principales", 40000],
    ["Cheesecake", "Postres", 14000]
]


# 2. PARAMETROS DE LA PROMOCION

CATEGORIA_OBJETIVO = "Platos principales"
UMBRAL_PRECIO = 30000
DESCUENTO = 0.15


# 3. FUNCION PARA CALCULAR EL PRECIO FINAL

def calcular_precio_final(categoria, precio_base):

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base * (1 - DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# 4. PROCEDIMIENTO PARA GENERAR EL INFORME

def generar_informe(menu):

    print("\n========================================")
    print(" INFORME DE PROMOCIONES DEL RESTAURANTE")
    print("========================================")

    for producto in menu:

        try:
            # VALIDAR LA ESTRUCTURA DEL PRODUCTO

            if len(producto) != 3:
                raise ValueError("El producto debe tener tres datos")

            # OBTENER LOS DATOS

            nombre = producto[0]
            categoria = producto[1]
            precio_base = float(producto[2])

            # VALIDAR EL NOMBRE

            if not isinstance(nombre, str) or not nombre.strip():
                raise ValueError("Nombre del producto no valido")

            # VALIDAR LA CATEGORIA

            if not isinstance(categoria, str) or not categoria.strip():
                raise ValueError("Categoria no valida")

            # VALIDAR EL PRECIO

            if precio_base <= 0:
                raise ValueError("El precio debe ser mayor que cero")

            # CALCULAR EL PRECIO FINAL

            precio_final = calcular_precio_final(
                categoria,
                precio_base
            )

            # MOSTRAR LOS RESULTADOS

            print("\nProducto:", nombre)
            print("Categoria:", categoria)
            print(f"Precio base: ${precio_base:,.0f}")
            print(f"Precio final: ${precio_final:,.0f}")

            if precio_final < precio_base:
                print("Promocion aplicada: 15%")
            else:
                print("Promocion aplicada: No")

            print("----------------------------------------")

        except (ValueError, TypeError, IndexError) as e:

            print("Error procesando producto:", e)
            print("----------------------------------------")


# 5. EJECUCION DEL PROGRAMA

generar_informe(MENU)

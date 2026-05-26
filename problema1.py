# Problema 1 - Clasificación de compromiso de sesiones
# Fundamentos de Programación - UNAD

def clasificar_sesion(duracion, clics):
    """
    Clasifica una sesión según duración (segundos) y número de clics.
    Retorna "Alto", "Medio" o "Bajo".
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(sesiones):
    """
    Recibe una matriz de sesiones y muestra el ID y clasificación de cada una.
    """
    print("=== INFORME DE COMPROMISO DE SESIONES ===\n")
    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        nivel = clasificar_sesion(duracion, clics)
        print(f"ID Cliente: {id_cliente} - Clasificación: {nivel}")

# --- Matriz de ejemplo con al menos 5 filas (ID, Duración seg, Clics) ---
sesiones = [
    [101, 200, 10],   # Alto
    [102, 50, 5],     # Bajo (duración < 60)
    [103, 120, 2],    # Bajo (clics < 3)
    [104, 90, 5],     # Medio
    [105, 30, 1],     # Bajo (ambas condiciones)
    [106, 180, 9],    # Medio (duración no > 180, pero clics > 8)
    [107, 250, 7]     # Medio (clics no > 8)
]

# --- Ejecución principal ---
if __name__ == "__main__":
    generar_informe(sesiones)

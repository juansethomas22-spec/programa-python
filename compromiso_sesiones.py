# Fase 5 - Evaluación Final POA
# Problema 1: Nivel de compromiso de sesiones de clientes

# Matriz de datos: [ID del cliente, duración (segundos), número de clics]
sesiones = [
    [101, 200, 10],
    [102, 45, 12],
    [103, 120, 5],
    [104, 300, 2],
    [105, 90, 8],
    [106, 180, 9],
]


def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según la duración y los clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


print("INFORME DE COMPROMISO DE SESIONES")
print("---------------------------------")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    nivel = clasificar_compromiso(duracion, clics)
    print(f"Cliente {id_cliente}: {nivel}")
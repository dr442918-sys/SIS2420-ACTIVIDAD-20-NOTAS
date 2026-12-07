"""Sistema de control de notas - Actividad 20 (SIS-2420).

Programa con menu interactivo para registrar calificaciones,
mostrarlas y calcular el promedio de un estudiante.
Las notas se guardan en el archivo datos/registros.txt
con el formato: estudiante;materia;nota
"""

import os

ARCHIVO = os.path.join("datos", "registros.txt")


def cargar_notas():
    """Lee el archivo y devuelve una lista de diccionarios."""
    notas = []
    if not os.path.exists(ARCHIVO):
        return notas
    with open(ARCHIVO, "r", encoding="utf-8") as f:
        for linea in f:
            partes = linea.strip().split(";")
            if len(partes) == 3:
                notas.append({
                    "estudiante": partes[0],
                    "materia": partes[1],
                    "nota": float(partes[2]),
                })
    return notas


def guardar_nota(registro):
    """Agrega una calificacion al final del archivo."""
    os.makedirs("datos", exist_ok=True)
    with open(ARCHIVO, "a", encoding="utf-8") as f:
        f.write(f"{registro['estudiante']};{registro['materia']};{registro['nota']}\n")


def leer_nota():
    """Pide una nota y repite hasta que sea un numero entre 0 y 100."""
    while True:
        texto = input("Nota (0 a 100): ")
        try:
            nota = float(texto)
        except ValueError:
            print("Error: debe ingresar un numero.")
            continue
        if 0 <= nota <= 100:
            return nota
        print("Error: la nota debe estar entre 0 y 100.")


def registrar_calificacion(notas):
    estudiante = input("Nombre del estudiante: ").strip()
    materia = input("Materia: ").strip()
    if not estudiante or not materia:
        print("Error: el estudiante y la materia son obligatorios.")
        return
    registro = {"estudiante": estudiante, "materia": materia, "nota": leer_nota()}
    notas.append(registro)
    guardar_nota(registro)
    print("Calificacion registrada correctamente.")


def mostrar_calificaciones(notas):
    if not notas:
        print("No hay calificaciones registradas.")
        return
    print(f"{'Estudiante':<20}{'Materia':<20}{'Nota':>6}")
    print("-" * 46)
    for r in notas:
        print(f"{r['estudiante']:<20}{r['materia']:<20}{r['nota']:>6.1f}")


def calcular_promedio(notas):
    estudiante = input("Nombre del estudiante: ").strip()
    suma = 0.0
    cantidad = 0
    for r in notas:
        if r["estudiante"].lower() == estudiante.lower():
            suma += r["nota"]
            cantidad += 1
    if cantidad == 0:
        print("No hay notas para ese estudiante.")
        return
    promedio = suma / cantidad
    estado = "APROBADO" if promedio >= 51 else "REPROBADO"
    print(f"Promedio de {estudiante}: {promedio:.2f} ({cantidad} notas) - {estado}")


def mostrar_menu():
    print("=" * 33)
    print("    SISTEMA DE CONTROL DE NOTAS")
    print("=" * 33)
    print("1. Registrar calificacion")
    print("2. Mostrar calificaciones")
    print("3. Calcular promedio")
    print("4. Salir")


def main():
    notas = cargar_notas()
    opcion = ""
    while opcion != "4":
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()
        if opcion == "1":
            registrar_calificacion(notas)
        elif opcion == "2":
            mostrar_calificaciones(notas)
        elif opcion == "3":
            calcular_promedio(notas)
        elif opcion == "4":
            print("Hasta luego.")
        else:
            print("Opcion invalida. Intente de nuevo.")
        print()


if __name__ == "__main__":
    main()

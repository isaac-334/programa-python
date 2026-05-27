# =====================================================================
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Solución al Problema 4: Videoteca Digital
# Enfoque: Programación Estructurada
# =====================================================================

def contar_titulos_criterio(matriz, umbral_calificacion, anio_limite):
    """
    Módulo (función) encargado de recorrer la matriz y contar 
    los títulos que cumplen simultáneamente con los dos criterios.
    """
    contador = 0
    
    # Recorremos fila por fila la matriz de la videoteca
    for pelicula in matriz:
        # pelicula[1] corresponde al Año de Lanzamiento
        # pelicula[2] corresponde a la Calificación
        if pelicula[2] >= umbral_calificacion and pelicula[1] >= anio_limite:
            contador += 1
            
    return contador


def main():
    # R1: Crear la matriz con 8 títulos (superando el mínimo de 7 requerido)
    # Formato de cada fila: [Título (str), Año (int), Calificación (float), Género (str)]
    videoteca = [
        ["Inception", 2010, 8.8, "Ciencia Ficción"],
        ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
        ["Parasite", 2019, 8.5, "Drama/Suspenso"],
        ["Dune: Part Two", 2024, 8.9, "Ciencia Ficción"],
        ["The Matrix", 1999, 8.7, "Ciencia Ficción"],
        ["Spider-Man: Into the Spider-Verse", 2018, 8.4, "Animación"],
        ["Everything Everywhere All at Once", 2022, 8.0, "Aventura/Sci-Fi"],
        ["Oppenheimer", 2023, 8.4, "Biografía/Drama"]
    ]
    
    print("==================================================")
    print("         BIENVENIDO A LA VIDEOTECA DIGITAL        ")
    print("==================================================")
    print(f"Títulos cargados en el sistema: {len(videoteca)}\n")
    
    # R2: Captura de datos de forma segura mediante manejo de excepciones
    try:
        umbral_calificacion = float(input("1. Ingrese el umbral de calificación mínima (1.0 a 10.0): "))
        anio_limite = int(input("2. Ingrese el año límite inferior (ej. 2015): "))
        
        # R3: Llamado al módulo lógico pasando la matriz y los parámetros ingresados
        total_coincidencias = contar_titulos_criterio(videoteca, umbral_calificacion, anio_limite)
        
        # R4: Salida y presentación del conteo total
        print("\n--------------------------------------------------")
        print("              RESULTADO DEL FILTRADO              ")
        print("--------------------------------------------------")
        print(f"Resultados encontrados: {total_coincidencias} título(s).")
        print(f"(Criterio: Calificación >= {umbral_calificacion} y Lanzamiento >= {anio_limite})")
        print("--------------------------------------------------\n")
        
    except ValueError:
        print("\n[ERROR]: Por favor, ingrese valores numéricos válidos para los filtros.")

# Punto de inicio de la ejecución del programa estructurado
if __name__ == "__main__":
    main()
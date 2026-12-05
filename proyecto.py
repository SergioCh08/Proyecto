import os
# Funcion nueva: os.path.exists()
# Referencia API Python: The Python Standard Library -> os.path -> os.path.exists(path)
# Uso: verifica si existe canciones.txt antes de crear o leer el archivo.
# if not os.path.exists(nombre_archivo):

import random
# Funcion nueva: random.random()
# Referencia API Python: The Python Standard Library -> random -> random.random()
# Uso: genera un numero decimal entre 0.0 y 1.0 para desempatar canciones con el mismo puntaje.
# desempate = random.random()


# AVANCE 1: Seleccion de proyecto
# Proyecto Libre: Recomendador musical!
print("RECOMENDADOR MUSICAL")


def pedir_entero(mensaje, por_defecto):
    try:
        return int(input(mensaje))
    except ValueError:
        print("Entrada no valida. Se usara un valor por defecto.")
        return por_defecto


# AVANCE 3: Incorpora a tu proyecto libre uso de funciones
# Funcion para calcular la compatibilidad de una cancion
def calcular_compatibilidad(
    genero_cancion,
    artista_cancion,
    mood_cancion,
    genero_usuario,
    segundo_genero,
    artista_usuario,
    mood_usuario,
):
    puntuacion = 0

    # AVANCE 2: Incorpora a tu proyecto libre operaciones con operadores
    # (Operadores aritmeticos y logicos para el calculo de compatibilidad)
    if genero_cancion == genero_usuario:
        puntuacion = puntuacion + 4

    if genero_cancion == segundo_genero:
        puntuacion = puntuacion + 2

    if artista_cancion == artista_usuario:
        puntuacion = puntuacion + 3

    if mood_cancion == mood_usuario:
        puntuacion = puntuacion + 3

    # Extra si coincide el genero principal y el mood al mismo tiempo
    if genero_cancion == genero_usuario and mood_cancion == mood_usuario:
        puntuacion = puntuacion + 2

    # Extra si coincide algun genero y el artista favorito
    if (
        genero_cancion == genero_usuario or genero_cancion == segundo_genero
    ) and artista_cancion == artista_usuario:
        puntuacion = puntuacion + 2

    return puntuacion


# Funcion para mostrar en pantalla una cancion recomendada y su puntaje final
def mostrar_recomendacion(posicion, nombre_cancion, artista_cancion, puntuacion):
    print("\n----------------------------------------")
    print("Recomendacion #" + str(posicion))
    print(nombre_cancion, "-", artista_cancion)
    print("Compatibilidad:", puntuacion, "puntos")
    print("----------------------------------------")


# Interaccion inicial con el usuario
nombre = input("Cual es tu nombre?: ")

# AVANCE 8: Manejo de cadenas (strings) - Normalizacion del nombre
nombre_limpio = nombre.strip().capitalize()
if nombre_limpio == "":
    nombre_limpio = "Amigo"
print("Hola,", nombre_limpio + "!")

# AVANCE 6: Incorpora a tu proyecto libre listas (arreglos)
historial_recomendaciones = []

# Crear canciones.txt de ejemplo si aun no existe para evitar errores
nombre_archivo = "canciones.txt"
if not os.path.exists(nombre_archivo):
    archivo_nuevo = open(nombre_archivo, "w")
    archivo_nuevo.write("Espresso,Pop,Sabrina Carpenter,Energico\n")
    archivo_nuevo.write("Houdini,Pop,Dua Lipa,Fiesta\n")
    archivo_nuevo.write("Save Your Tears,R&B,The Weeknd,Romantico\n")
    archivo_nuevo.write("Mantra,K-Pop,Jennie,Energico\n")
    archivo_nuevo.write("WILDFLOWER,Pop,Billie Eilish,Relajado\n")
    archivo_nuevo.write("Essence,Afrobeats,The Weeknd,Relajado\n")
    archivo_nuevo.write("Please Please Please,Pop,Sabrina Carpenter,Romantico\n")
    archivo_nuevo.write("Training Season,Pop,Dua Lipa,Energico\n")
    archivo_nuevo.write("Blinding Lights,R&B,The Weeknd,Fiesta\n")
    archivo_nuevo.write("like JENNIE,K-Pop,Jennie,Fiesta\n")
    archivo_nuevo.close()

# AVANCE 7 y 9: Manejo de archivos + lista anidada (matriz) con la lista de canciones
catalogo_detalles = []
archivo = open(nombre_archivo, "r")
for linea in archivo:
    if linea.strip() != "":
        cancion_lista = linea.strip().split(",")
        if len(cancion_lista) >= 4:
            catalogo_detalles.append(cancion_lista)
archivo.close()

# AVANCE 5: Incorpora a tu proyecto libre estructuras de repeticion (ciclos)
continuar = "si"
while continuar.strip().lower() == "si":
    print("\nVamos a encontrar musica que podria gustarte.")

    # Seleccion del genero musical principal
    print("\nSelecciona tu genero musical favorito:")
    print("1. Pop")
    print("2. K-Pop")
    print("3. R&B")
    print("4. Afrobeats")

    # AVANCE 4: Incorpora a tu proyecto libre estructuras de decision
    opcion = pedir_entero("Selecciona una opcion (1-4): ", 1)
    if opcion == 1:
        genero_usuario = "Pop"
    elif opcion == 2:
        genero_usuario = "K-Pop"
    elif opcion == 3:
        genero_usuario = "R&B"
    elif opcion == 4:
        genero_usuario = "Afrobeats"
    else:
        genero_usuario = "Pop"
        print("Opcion no valida. Se utilizara Pop por defecto.")

    # Seleccion del segundo genero musical de preferencia
    print("\nSelecciona otro genero que tambien te guste:")
    print("1. Pop")
    print("2. K-Pop")
    print("3. R&B")
    print("4. Afrobeats")
    opcion = pedir_entero("Selecciona una opcion (1-4): ", 1)
    if opcion == 1:
        segundo_genero = "Pop"
    elif opcion == 2:
        segundo_genero = "K-Pop"
    elif opcion == 3:
        segundo_genero = "R&B"
    elif opcion == 4:
        segundo_genero = "Afrobeats"
    else:
        segundo_genero = "Pop"
        print("Opcion no valida. Se utilizara Pop por defecto.")

    # Seleccion del artista favorito
    print("\nSelecciona un artista que te guste:")
    print("1. Sabrina Carpenter")
    print("2. Dua Lipa")
    print("3. The Weeknd")
    print("4. Jennie")
    print("5. Billie Eilish")
    print("6. Ninguno en especial")
    opcion = pedir_entero("Selecciona una opcion (1-6): ", 6)
    if opcion == 1:
        artista_usuario = "Sabrina Carpenter"
    elif opcion == 2:
        artista_usuario = "Dua Lipa"
    elif opcion == 3:
        artista_usuario = "The Weeknd"
    elif opcion == 4:
        artista_usuario = "Jennie"
    elif opcion == 5:
        artista_usuario = "Billie Eilish"
    else:
        artista_usuario = "Ninguno"

    # Seleccion del tipo de musica / estado de animo (mood)
    print("\nQue tipo de musica quieres escuchar?")
    print("1. Energetica")
    print("2. Para fiesta")
    print("3. Relajada")
    print("4. Romantica")
    opcion = pedir_entero("Selecciona una opcion (1-4): ", 1)
    if opcion == 1:
        mood_usuario = "Energico"
    elif opcion == 2:
        mood_usuario = "Fiesta"
    elif opcion == 3:
        mood_usuario = "Relajado"
    elif opcion == 4:
        mood_usuario = "Romantico"
    else:
        mood_usuario = "Energico"
        print("Opcion no valida. Se utilizara musica energetica por defecto.")

    # Calculo de compatibilidad recorriendo la lista de canciones cargada del archivo
    canciones_evaluadas = []

    for cancion in catalogo_detalles:
        puntaje_actual = calcular_compatibilidad(
            cancion[1],
            cancion[2],
            cancion[3],
            genero_usuario,
            segundo_genero,
            artista_usuario,
            mood_usuario,
        )
        # Agregamos un numero aleatorio pequeno para desempatar de forma variada
        desempate = random.random()
        canciones_evaluadas.append([puntaje_actual, desempate, cancion])

    # Ordenar de mayor a menor puntaje
    # Metodo nuevo: str.replace()
    # Referencia API Python: The Python Standard Library -> Built-in Types -> str.replace(old, new)
    # Uso: cambia "PUNTOS" por "PTS" al imprimir el historial de la sesion.
    canciones_evaluadas.sort(reverse=True)

    # Tomar hasta 5 recomendaciones
    top_recomendaciones = canciones_evaluadas[:5]

    if len(top_recomendaciones) > 0:
        mayor_puntaje = top_recomendaciones[0][0]
        if mayor_puntaje >= 9:
            print("\nEncontramos canciones con alta compatibilidad!")
        elif mayor_puntaje >= 6:
            print("\nEncontramos canciones con compatibilidad moderada.")
        else:
            print("\nLa compatibilidad con las canciones disponibles es baja.")

        print("\nTus", len(top_recomendaciones), "canciones recomendadas:")
        posicion = 1
        for item in top_recomendaciones:
            puntaje_rec = item[0]
            cancion_rec = item[2]
            nombre_cancion_rec = cancion_rec[0]
            artista_cancion_rec = cancion_rec[2]

            mostrar_recomendacion(
                posicion, nombre_cancion_rec, artista_cancion_rec, puntaje_rec
            )

            # AVANCE 6 y 8: Uso del .append() y strings
            recomendacion_texto = (
                f"{nombre_cancion_rec} - {artista_cancion_rec} ({puntaje_rec} puntos)".upper()
            )
            historial_recomendaciones.append(recomendacion_texto)
            posicion = posicion + 1
    else:
        print("\nNo hay canciones en el catalogo para recomendar.")

    # Preguntar al usuario si desea realizar otra consulta
    continuar = input("\nTe gustaria buscar otra recomendacion musical? (si/no): ")

# AVANCE 7: Recorrer la lista anidada (matriz) utilizando un ciclo anidado
print("\n========================================")
print("INFORMACION GENERAL DEL CATALOGO (MATRIZ):")
print("========================================")
for fila in catalogo_detalles:
    datos_fila = ""
    for dato in fila:
        if datos_fila == "":
            datos_fila = dato
        else:
            datos_fila = datos_fila + " | " + dato
    print("Cancion y detalles:", datos_fila)

# AVANCE 6 & 8: Recorrer la lista de cadenas
if len(historial_recomendaciones) > 0:
    print("\n========================================")
    print(f"HISTORIAL DE RECOMENDACIONES DE LA SESION DE: {nombre_limpio.upper()}")
    print("========================================")
    for cancion_guardada in historial_recomendaciones:
        cancion_formateada = cancion_guardada.replace("PUNTOS", "PTS")
        print("", cancion_formateada)
    print("========================================")

# Mensaje final al salir del programa
print("FIN DEL RECOMENDADOR")
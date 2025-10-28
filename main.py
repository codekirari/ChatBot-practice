# Generation
# ==========================
# Parte 1. Inicio de sesión
# ==========================
#1. Define un usuario y una contraseña directamente en el código (hardcodeado).

usuario_correcto = "admin"
contraseña_correcta = "1234"
intentos = 0
# 2. Solicita al usuario ingresar sus credenciales.
# Permite hasta tres intentos.
# 4. Si los datos son correctos, el programa continúa.

while intentos < 3:
    usuario = input("Ingrese su usuario: ")
    contraseña = input("Ingrese su contraseña: ")

    if usuario == usuario_correcto and contraseña == contraseña_correcta:
        print("Datos correctos. Bienvenidx")
        break
    else:
        intentos += 1
        print("Usuario y/o contraseña incorrectos. Le quedan", 3 - intentos, "intentos.")
# 5. Si se superan los tres intentos fallidos, el programa se cierra mostrando un mensaje de acceso 
# denegado
if intentos == 3:
    print("Has superado el número de intentos permitidos.")
    exit()  # Cierra el programa


# ==========================
# Parte 2. Menú principal
# ==========================

# Lista de datos
datos = ["Películas", "Música", "Libros", "Deportes", "Viajes"]

# Diccionario de información 
informacion = {
    "nombre": "Luna",
    "tipo": "asistente virtual",
    "version": "1.0",
    "lenguaje": "Español",
    "color_favorito": "Púrpura"
}
# 1. Muestra opciones numeradas al usuario.

# 2. El usuario elige qué desea hacer (por ejemplo: ver información, agregar datos, eliminar datos, 
# realizar cálculos, etc.).
opcion = 0
while opcion != 4:
    print("\n----- Menú Principal -----")
    print("1. Ver Información del asistente")
    print("2. Ver Datos")
    print("3. Agregar o Eliminar Datos")  # ← cambiamos esta línea
    print("4. Salir")
    print("-------------------------")
# 3. Usa estructuras condicionales para ejecutar una acción distinta según la opción elegida.
# 4. Permite volver al menú principal después de cada acción.

    try:
        opcion = int(input("Elija una opción: "))
    except ValueError:
        print("Debe ingresar un número. Intente nuevamente.")
        continue

    if opcion == 1:
        print("\nInformación del asistente:")
        for clave, valor in informacion.items():
            print(clave, ":", valor)

    elif opcion == 2:
        print("\nLista de datos:")
        for i in range(len(datos)):
            print(i + 1, "-", datos[i])

    elif opcion == 3:
        # Nueva opción 3: permite agregar o eliminar datos
        print("\nGestión de Datos:")
        print("a) Agregar un dato nuevo")
        print("b) Eliminar un dato existente")
        accion = input("Elija una opción (a/b): ").lower()

        if accion == "a":
            nuevo_dato = input("Ingrese el nuevo dato: ")
            datos.append(nuevo_dato)
            print("Dato agregado correctamente.")
            print("Lista actualizada:", datos)

        elif accion == "b":
            eliminar = input("Ingrese el dato que desea eliminar: ")
            if eliminar in datos:
                datos.remove(eliminar)
                print("Dato eliminado correctamente.")
            else:
                print("se dato no se encuentra en la lista.")
            print("Lista actualizada:", datos)
        else:
            print("Opción no válida. Intente nuevamente.")

# 5. Solo finaliza cuando el usuario selecciona la opción de “Salir”
    elif opcion == 4:
        print("Saliendo del asistente...")

    else:
        print("Opción no válida. Intente nuevamente.")


# ==========================
# Parte 3. Gestión de información personal
# ==========================
# Usar diccionarios para guardar, modificar o eliminar información.
# 1. Crea un diccionario con algunos datos básicos del usuario (nombre, edad, color favorito).
# 2. Permite al usuario:
# •Consultar los datos almacenados.
# •Agregar nueva información.
# •Eliminar algún dato existente.
# 3. Cada cambio debe verse reflejado inmediatamente en el diccionario.
# 4. Al mostrar los datos, recorre el diccionario para imprimir todas las claves y valores.
# Parte
usuario_info = {
    "nombre": "Zuko",
    "edad": "50",
    "color_favorito": "Gris"
}

opcion = ""
while opcion != "4":
    print("\n---'''' Menú ''''---")
    print("1. Consultar datos")
    print("2. Agregar dato")
    print("3. Eliminar dato")
    print("4. Volver al menú principal")
    opcion = input("Elija una opción: ")

    if opcion == "1":
        print("\nDatos del usuario:")
        for clave, valor in usuario_info.items():
            print(clave, ":", valor)

    elif opcion == "2":
        nueva_clave = input("Ingrese el nombre del nuevo dato: ")
        nuevo_valor = input("Ingrese el valor del nuevo dato: ")
        usuario_info[nueva_clave] = nuevo_valor
        print("Dato agregado correctamente.")

    elif opcion == "3":
        clave_eliminar = input("Ingrese el nombre del dato que desea eliminar: ")
        if clave_eliminar in usuario_info:
            del usuario_info[clave_eliminar]
            print("Dato eliminado correctamente.")
        else:
            print("Ese dato no existe.")

    elif opcion == "4":
        print("Volviendo al menú principal...")
    else:
        print("Opción incorrecta. Vuelva a intentar.")


# ==========================
# Parte 4. Interacciones dinámicas
# ==========================


# 1. Si el usuario escribe un saludo (“hola”, “buenas”...), el asistente responde aleatoriamente con un 
# saludo distinto.
# 2. Si el usuario pregunta por algo que está en su perfil (ej“cuál es mi color favorito”), el asistente 
# busca en el diccionario y responde con el valor correspondiente.
# 3. Si el usuario escribe algo que no entiende, el asistente responde con un mensaje genérico, tipo 
# “no tengo información sobre eso aún”.
# 4. Utiliza repeticiones para mantener la conversación hasta que el usuario decida salir

import random

saludos = ["Hola!", "Buenas!", "Qué gusto verte!", "Hola, bienvenidx!"]

print("\n💬 Ahora puedes hablar con el asistente. Escribe 'salir' para terminar.")
while True:
    mensaje = input("Tú: ").lower()

    if mensaje == "salir":
        print("Asistente: Hasta luego!")
        break
    elif mensaje == "hola" or mensaje == "buenas":
        print("Asistente:", random.choice(saludos))
    elif "nombre" in mensaje:
        print("Asistente: Tu nombre es", usuario_info.get("nombre", "no registrado"))
    elif "edad" in mensaje:
        print("Asistente: Tienes", usuario_info.get("edad", "no registrada"), "años.")
    elif "color favorito" in mensaje:
        print("Asistente: Tu color favorito es", usuario_info.get("color_favorito", "no registrado"))
    else:
        print("Asistente: No tengo información sobre eso")

mascotas = []
ejecutando = True


def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar mascota")
    print("2. Buscar mascota")
    print("3. Eliminar mascota")
    print("4. Actualizar estado")
    print("5. Mostrar mascotas")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    opcion_valida = False
    opcion = 0
    while not opcion_valida:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))
            if 1 <= opcion <= 6:
                opcion_valida = True
            else:
                print("Error: Debe ingresar un número entre 1 y 6.")
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")
    return opcion


def validar_nombre(nombre):
    return isinstance(nombre, str) and nombre.strip() != ""


def validar_edad(edad):
    return isinstance(edad, int) and edad > 0


def validar_peso(peso):
    return isinstance(peso, float) and peso > 0.0


def agregar_mascota(lista_mascotas):
    nombre = input("Ingrese el nombre de la mascota: ")
    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacío ni contener solo espacios.")
        return

    try:
        edad = int(input("Ingrese la edad de la mascota (años): "))
    except ValueError:
        print("Error: La edad debe ser un número entero.")
        return

    if not validar_edad(edad):
        print("Error: La edad debe ser un número entero mayor que cero.")
        return

    try:
        peso = float(input("Ingrese el peso de la mascota (kg): "))
    except ValueError:
        print("Error: El peso debe ser un número decimal válido.")
        return

    if not validar_peso(peso):
        print("Error: El peso debe ser un número decimal mayor que cero.")
        return

    nueva_mascota = {
        "nombre": nombre,
        "edad": edad,
        "peso": peso,
        "adoptado": False
    }
    lista_mascotas.append(nueva_mascota)
    print("Mascota registrada correctamente.")


def buscar_mascota(lista_mascotas, nombre_buscado):
    indice = 0
    tamanio = len(lista_mascotas)
    posicion_encontrada = -1

    while indice < tamanio and posicion_encontrada == -1:
        if lista_mascotas[indice]["nombre"] == nombre_buscado:
            posicion_encontrada = indice
        indice = indice + 1

    return posicion_encontrada


def eliminar_mascota(lista_mascotas):
    nombre_eliminar = input("Ingrese el nombre de la mascota a eliminar: ")
    posicion = buscar_mascota(lista_mascotas, nombre_eliminar)

    if posicion != -1:
        lista_mascotas.pop(posicion)
        print(f"La mascota '{nombre_eliminar}' ha sido eliminada.")
    else:
        print(f"La mascota '{nombre_eliminar}' no se encuentra registrada.")


def actualizar_estado(lista_mascotas):
    indice = 0
    tamanio = len(lista_mascotas)

    while indice < tamanio:
        if lista_mascotas[indice]["peso"] <= 15.0:
            lista_mascotas[indice]["adoptado"] = True
        else:
            lista_mascotas[indice]["adoptado"] = False
        indice = indice + 1


def mostrar_mascotas(lista_mascotas):
    actualizar_estado(lista_mascotas)
    print("=== LISTA DE MASCOTAS ===")

    indice = 0
    tamanio = len(lista_mascotas)
    while indice < tamanio:
        mascota = lista_mascotas[indice]
        estado_texto = "ADOPTADO" if mascota["adoptado"] else "EN ADOPCION"
        print(f"Nombre: {mascota['nombre']}")
        print(f"Edad: {mascota['edad']}")
        print(f"Peso: {mascota['peso']}")
        print(f"Estado: {estado_texto}")
        print("********************************************")
        indice = indice + 1


while ejecutando:
    mostrar_menu()
    opcion_elegida = leer_opcion()

    match opcion_elegida:
        case 1:
            agregar_mascota(mascotas)
        case 2:
            nombre_buscar = input("Ingrese el nombre exacto de la mascota a buscar: ")
            pos = buscar_mascota(mascotas, nombre_buscar)
            if pos != -1:
                mascota_hallada = mascotas[pos]
                estado_hallado = "ADOPTADO" if mascota_hallada["adoptado"] else "EN ADOPCION"
                print(f"Mascota encontrada en la posición {pos}:")
                print(f"Nombre: {mascota_hallada['nombre']}")
                print(f"Edad: {mascota_hallada['edad']}")
                print(f"Peso: {mascota_hallada['peso']}")
                print(f"Estado: {estado_hallado}")
            else:
                print(f"La mascota '{nombre_buscar}' no se encuentra registrada.")
        case 3:
            eliminar_mascota(mascotas)
        case 4:
            actualizar_estado(mascotas)
            print("Estado de adopción actualizado para todas las mascotas.")
        case 5:
            mostrar_mascotas(mascotas)
        case 6:
            ejecutando = False
            print("Gracias por usar el sistema. Vuelva Pronto")
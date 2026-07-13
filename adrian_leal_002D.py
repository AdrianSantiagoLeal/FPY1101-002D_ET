peliculas = {}
cartelera = {}

def menu():
    codigo = ""
    while True:
        print("\n========== MENÚ PRINCIPAL ==========\n1. Cupos por género\n2. Búsqueda de películas por rango de precio\n3. Actualizar precio de película\n4. Agregar película\n5. Eliminar película\n6. Salir\n=====================================")
        while True:
            opc = 0
            try:
                opc = int(input("Opcion: "))
                if opc < 1 or opc > 6:
                    print("Las opciones son (1-2-3-4-5-6)")
                else: break
            except:
                print("Debe seleccionar una opción válida")
        if opc == 1:
            genero = ""
            cupos_genero(genero)
        if opc == 2:
            p_min = 0
            p_max = 0
            while True:
                try:
                    p_min = int(input("Precio minimo: "))
                    p_max = int(input("Precio maximo: "))
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        break
                    else:
                        print("El precio minimo debe ser menor al precio maximo")
                except:
                    print("Debe ingresar valores enteros")
            while True:  
                busqueda_precio(p_min, p_max)
                break
        if opc == 3:
            actualizar_precio()
        if opc == 4:
            agregar_pelicula()
        if opc == 5:
            eliminar_pelicula(codigo)
        if opc == 6:
            print("Programa finalizado.")
            print(":)" * 50)
            break



def cupos_genero(genero):
    while True:
        genero = ((input("Genero: ").strip()).lower())
        if len(genero) == 0:
            print("El genero no puede estar vacio")
        else:
            for codigo in peliculas:
                if peliculas[codigo][1] == genero:
                    print(f"\nEl total de cupos disponibles es: {cartelera[codigo][1]}")
                    menu()
                else:
                    print("\nNo hay peliculas con ese genero")
                    menu()


def busqueda_precio(p_min, p_max):
    for codigo in cartelera:
        precio = cartelera[codigo][0]
        cupos = cartelera[codigo][1]
        
        if codigo not in peliculas:
            print("No hay peliculas registradas")
        if p_min <= precio <= p_max and cupos > 0:
            print(f"\nTitulo: {peliculas[codigo][0]}--{codigo}")
        else:
            print("No hay películas en ese rango de precios.")


def actualizar_precio():
    while True:
        codigo = ((input("Codigo: ").strip()).lower())
        if len(codigo) == 0:
            print("El codigo no puede estar vacio")
        if codigo in cartelera:
            while True:
                try:
                    nuevo_precio = int(input("Nuevo precio: "))
                    if nuevo_precio < 1:
                        print("El nuevo precio debe ser un numero positivo")
                    else:
                        cartelera[codigo][0] = nuevo_precio
                        return True
                except:
                    print("Solo caracteres numericos")
        if codigo not in cartelera:
            print("Codigo inexistente")
            while True:
                choice = ((input("¿Desea actualizar otro precio? (s/n): ").strip()).lower())
                if len(choice) == 0:
                    print("Ingrese dato correcto")
                if choice == "s":
                    break
                if choice == "n":
                    menu()
                else:
                    print("Las opciones son (s/n)")
        



def agregar_pelicula():
    while True:
        codigo = ((input("\nCodigo: ").strip()).lower())
        if len(codigo) == 0:
            print("El codigo no puede estar vacio")
        if codigo in peliculas:
            print("La pelicula ya existe")
        else:
            break
    while True:
        titulo = ((input("Titulo: ").strip()).lower())
        if len(titulo) == 0:
            print("El titulo no puede estar vacio")
        else:
            break
    while True:
        genero = ((input("Genero: ").strip()).lower())
        if len(genero) == 0:
            print("Genero no puede estar vacio")
        else:
            break
    while True:
        try:
            duracion_min = int(input("Duracion (Minutos): "))
            if duracion_min < 1:
                print("La duracion no puede ser menor a 0")
            else:
                break
        except:
            print("Solo se permiten caracteres numericos")
    while True:
        clasificacion = ((input("Clasificacion (A-B-C): ").strip()).upper())
        if len(clasificacion) > 1:
            print("La clasificacion solo puede ser (A, B o C)")
        elif len(clasificacion) < 1:
            print("La clasificacion no puede estar vacia")
        if clasificacion == "A" or clasificacion == "B" or clasificacion == "C":
            break
    while True:
        idioma = ((input("Idioma: ").strip()).lower())
        if len(idioma) == 0:
            print("El idioma no puede estar vacio")
        else:
            break
    while True:
        es_3d = False
        choice = ((input("¿La pelicula es 3D? (s/n): ").strip()).lower())
        if len(choice) == 0:
            print("Ingrese dato correcto")
        if choice == "s":
            print("Ingresado correctamente")
            es_3d = True
            break
        if choice == "n":
            print("Ingresado correctamente")
            break
        else:
            print("Las opciones son (s/n)")
    while True:
        try:
            precio = int(input("Precio: "))
            if precio < 1:
                print("El precio no puede ser igual o menor que 0")
            else:
                break
        except:
            print("Solo se aceptan caracteres numericos")
    while True:
        try:
            cupos = int(input("Cupos: "))
            if cupos < 0:
                print("El cupo a ingresar debe ser igual o mayor que 0")
            else:
                peliculas[codigo] = [titulo, genero, duracion_min, clasificacion, idioma, es_3d]
                cartelera[codigo] = [precio, cupos]

                break
        except:
            print("Solo se aceptan caracteres numericos")
    


def eliminar_pelicula(codigo):
    while True:
        codigo = ((input("\nCodigo: ").strip()).lower())
        if codigo not in peliculas:
            print("El codigo no existe")
            return False
        if codigo in peliculas:
            del peliculas[codigo]
            del cartelera[codigo]
            print("Pelicula eliminada")
            return True


menu()


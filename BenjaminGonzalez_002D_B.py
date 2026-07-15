peliculas = {
'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español',
False],
'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles',
False]

}

cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3]
}

def mostrar_menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Cupos por género
2. Búsqueda de películas por rango de precio
3. Actualizar precio de película
4. Agregar película
5. Eliminar película
6. Salir
=====================================""")
    
def validar_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opcion (1-6):"))
            if 1<= opcion <= 6:
                return opcion 
            print("Error: Debe seleccionar una opción válida")
        except:
            print("Error: Ingrese un número entero como opcion!.")


def validar_codigo(valor,peliculas):
    if " " in valor:
        return False
    if buscar_codigo(valor,peliculas) >= 0:
        return False
    return True

def validar_titulo(valor):
    if " " in valor:
        return False
    return True
    
def validar_genero(valor):
    if " " in valor:
        return False
    return True

def validar_duracion_min(valor):
    try:
        duracion_min = int(valor)
        if valor > 0:
            return True
        return False
    except:
        return False
    
def validar_clasificacion(valor):
    if valor not in ("A","B","C"):
        return False
    return True

def validar_idioma(valor:str):
    if " " in valor:
        return False
    return True

def validar_es3d(valor):
    if valor.upper() == "S":
        return True
    elif valor.upper() == "N":
        return False

def validar_precio(valor):
    try:
        precio = int(valor)
        if precio > 0:
            return True
        return False
    except:
        return False
    
def validar_cupos(valor):
    try:
        cupos = int(valor)    
        if cupos > 0:
            return True
        return False
    except:
        return False
    
def buscar_codigo(codigo,peliculas):
    for k in peliculas:
        if k == codigo:
            return True
    return False

def agregar_pelicula(codigo,titulo,genero,duracion_min,clasificacion,idioma,es_3d,precio,cupos,peliculas,cartelera):
    if codigo in peliculas:
        print("Ya existe esta pelicula!.")
        return
    peliculas[codigo] = [titulo,genero,duracion_min,clasificacion,idioma,es_3d]
    cartelera[codigo] = [precio,cupos]
    print("Pelicula agregada exitosamente!.")


def eliminar_pelicula(codigo,peliculas):
    if buscar_codigo(codigo,peliculas):
        peliculas.pop(codigo)
        cartelera.pop(codigo)
        return True
    return False

def cupones_por_genero(genero):
    contador = 0
    for v in peliculas.values():
        if genero.upper() == v[1]:
            pass

        
def busqueda_precio(p_min,p_max):
    for v in cartelera.values():
        pass

def actualizar_precio_pelicula(codigo,nuevo_precio):
    if buscar_codigo(codigo,peliculas):
        pass

while True:
    mostrar_menu()
    opcion = validar_opcion()
    if opcion == 1:
        genero = input("Ingrese un nombre de genero (pelicula):")

    elif opcion == 2:
        while True:
            try:
                precio_minimo = int(input("Ingrese precio minimo:"))
                if precio_minimo > 0 or precio_minimo <= precio_maximo:
                    break
                print("Error: El Precio minimo no puede ser menor que 0")
            except:
                print("Error: Ingrese un numero entero como precio!.") 
        while True:
            try:
                precio_maximo = int(input("Ingrese precio maximo:"))
                if precio_maximo >= precio_minimo :
                    break
                print("Error: El precio maximo no puede ser menor que el precio minimo!.")
            except:
                print("Error:Ingrese un numero como opcion!.")
    elif opcion == 3:
        nuevo_codigo = print("Ingrese el codigo de la pelicula:")
        nuevamente = ("¿Desea actualizar otro precio (s/n):?")
        if nuevamente.upper() == "S":
            nuevo_codigo = print("Ingrese el codigo de la pelicula:")
        else:
            if nuevamente.upper() == "N":
                continue
    elif opcion == 4:
        while True:
            codigo = print("Ingrese codigo:")
            if validar_codigo(codigo,peliculas):
                break
            print("Error: Codigo ingresado incorrecto!.")
        while True :
            titulo = print("Ingrese titulo:")
            if validar_titulo(titulo):
                break
            print("Error: Titulo ingresado incorrecto!.")
        while True:
            genero = input("Ingrese genero:")
            if validar_genero(genero):
                break
            print("Error: Genero ingresado incorrecto!.")
        while True:
            duracion_min = input("Ingrese duracion (en minutos):")
            if validar_duracion_min(duracion_min):
                break
            print("Error : Duracion incorrecta!. ")
        while True:
            clasificacion = ("Ingrese clasificacion (A/B/C):")
            if validar_clasificacion(clasificacion):
                break
            print("Error: Clasificacion incorrecta!.")
        while True:
            idioma = input("Ingrese idioma:")
            if validar_idioma(idioma):
                break
            print("Error: Idioma incorrecto!.")
        while True:
            es_3d = input("Es 3D la pelicula (s/n):")
            if validar_es3d(es_3d):
                break
            print("Error: Validacion si es 3D incorrecta!.")
        while True:
            precio = input("Ingrese precio:")
            if validar_precio(precio):
                break
            print("Error: Precio ingresado incorrecto!.")
        while True:
            cupos = input("Ingrese cupos:")
            if validar_cupos(cupos):
                break
            print("Error: Cupos ingresados incorrectos!.")
        
        agregar_pelicula.append(peliculas,cartelera)
        print("Peliculado agregada exitosamente!.")

    elif opcion == 5:
        pelicula_a_eliminar = input("Ingrese codigo a eliminar:")
        if eliminar_pelicula(pelicula_a_eliminar,peliculas):
            print("Película eliminada exitosamente!.")
        else:
            print("El código no existe.")
    elif opcion == 6:
        print("Programa finalizado.")
        break
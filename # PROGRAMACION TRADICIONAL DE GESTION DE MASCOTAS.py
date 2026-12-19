# PROGRAMA DE GESTION DE MASCOTAS
# PROGRAMA TRADICIONAL
# Funcion para registrar una mascota 

def registrar_mascota():
    print("Registro de Mascota")

    # Solicitamos los datos al usuario
    nombre = input("Ingrese el nombre de la mascota:")
    especie = input("Ingrese la especie:")
    edad = int(input("Ingrese la edad:"))


   # Devolvemos los datos registrados

    return nombre, especie, edad

   # Funcion para mostrar la informacion
def mostrar_mascota(nombre, especie, edad):
    print("\n Informacion de la Mascota")
    print("Nombre:", nombre)
    print("Especie", especie)
    print("Edad:", edad, "años")

    # Programa Principal
nombre, especie, edad = registrar_mascota()

mostrar_mascota(nombre, especie, edad)


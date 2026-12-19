# Programa 2 - Programación Orientada a Objetos
# Archivo principal: aquí se crean los objetos y se usan sus métodos.


from mascota import Mascota


def main():
    print("=== Sistema de mascotas (POO) ===\n")

    # Creo dos objetos a partir de la misma clase.
    # Cada uno guarda sus propios datos.
    mascota1 = Mascota("Lucky", "Perro", 3)
    mascota2 = Mascota("Mimi", "Gato", 1)

    # Además dejo que el usuario registre una tercera desde el teclado
    print("Registra una mascota más:")
    nombre = input("Nombre: ").strip()
    especie = input("Especie: ").strip()
    edad_texto = input("Edad en años: ").strip()
    edad = int(edad_texto) if edad_texto.isdigit() else 0
    mascota3 = Mascota(nombre, especie, edad)

    # Recorro la lista y llamo a los métodos de cada objeto
    mascotas = [mascota1, mascota2, mascota3]
    for numero, mascota in enumerate(mascotas, start=1):
        print(f"\n--- Mascota {numero} ---")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


# Esto hace que main() solo se ejecute si corro este archivo directamente
if __name__ == "__main__":
    principal()
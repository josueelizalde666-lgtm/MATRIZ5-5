# CREAMOS LA CLASE

class Mascota:

 # Constructor de la clase

    def _init_(self, nombre, edad, especie):
        self.nombre=nombre
        self.edad=edad
        self.especie=especie
# Metodo para mostrar la informacion de la mascota
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad)

# Metodo para mostar el sonido de la mascota
    def hacer_sonido(self):        
        if self .especie.lower()== "perro":
            print(self.nombre,"dice: ¡guau guau!")
        elif self.especie.lower()=="gato":
            print(self.nombre,"dice:¡Miau miau!")
        else:
            print(self.nombre,"hace un sonido")
    
class Motocicleta:
    def __init__(self, marca, modelo, color):
        self . marca = marca
        self . modelo = modelo
        self . color = color
        self . velocidad = 0
        
        

    def encender(self):
            print("La Motocicleta esta encendida")

    def acelerar(self):
            print("velocidad actual:", self . velocidad, "km/h")

    def frenar(self):
            self . velocidad = 0
            print("La motocicleta se ha detenido")
# crear al odjeto         
moto1 = Motocicleta("Yamaha","FZ","Negro")
# Mostrar Inforacion
print("Datos de la Motocicleta")
print("marca:.", moto1 . marca)
print("modelo:", moto1 . modelo)
print("color:", moto1 . color)
                   
# Ejecutar estas acciones
moto1 . encender()
moto1 . acelerar()
moto1 . frenar()

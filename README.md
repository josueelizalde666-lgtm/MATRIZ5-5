Semana 3 – Programación Tradicional vs. POO en Python
Estudiante: Josué Alexander Elizalde Zambrano : Programación Orientada a Objetos (F) – UEA Periodo: 2026 – 2027

¿Qué hay en este repositorio?
Hice un pequeño sistema para registrar mascotas (nombre, especie y edad) y lo resolví dos veces, de dos formas distintas, para poder comparar.

├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md

1. Programación tradicional ( programacion_tradicional/tradicional.py)
Usa solo variables y dos funciones: registrar_mascota(), que pide los datos por teclado, y mostrar_mascota(), que los imprime ordenados. No tiene clases ni objetos. Le agregué una validación para que la edad sea un número y el programa no se caiga.

2. Programación orientada a objetos ( programacion_poo/)
mascota.pytiene la clase Mascotacon los atributos nombre, especiey edad, y los métodos mostrar_informacion()y hacer_sonido().
main.pyimporta la clase, crea dos objetos (Canela y Michi), deja registrar una tercera mascota por teclado y llama a los métodos de cada una.


¿Cómo ejecutarlo?
cd programacion_tradicional
python tradicional.py

cd programacion_tradicional
python tradicional.py

cd ../programacion_poo
python main.py

Al hacer el mismo ejercicio dos veces me di cuenta de que el resultado en pantalla es casi igual, pero la manera de pensar cambia bastante.

En la versión tradicional los datos andan "sueltos": el nombre, la especie y la edad son tres variables separadas que tengo que ir pasando de una función a otra. Con una sola mascota no pasa nada, pero si quisiera manejar diez tendría que crear un montón de variables o listas paralelas, y ahí es fácil confundirse.

En la versión con POO los datos y lo que se puede hacer con ellos quedan juntos dentro de la clase Mascota. Crear otra mascota es solo una línea, y cada objeto se encarga de mostrar su propia información. También me gustó separar el código en dos archivos, porque si mañana quiero agregarle algo a la mascota (por ejemplo, el nombre del dueño) sé que tengo que ir a mascota.pyy no buscar por todo el programa.

Para algo pequeño y rápido la forma tradicional es más directa y se escribe en menos tiempo. Pero para un sistema que va a crecer, la POO se ve más ordenada y fácil de mantener. Creo que esa es la idea principal que me deja esta semana.

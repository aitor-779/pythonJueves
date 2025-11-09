"""
ENUNCIADOS
Ejercicio 1
Gestión de biblioteca personal
Crea una lista con los 5 libros que más te gusten. Añade un nuevo libro al final, inserta otro en la segunda posición y ordena la lista alfabéticamente. Muestra el resultado final.
Objetivo: Practicar append(), insert() y sort()

Ejercicio 2
Sistema de coordenadas 3D
Define una tupla con tres coordenadas espaciales (x, y, z) para representar un punto en el espacio tridimensional. Utiliza desempaquetado para asignar cada coordenada a una variable individual y muéstralas con etiquetas descriptivas.

Ejercicio 3
Directorio de contactos
Crea un diccionario con el nombre y la edad de tres personas de tu entorno. Añade una nueva persona, actualiza la edad de otra, y muestra únicamente las claves (nombres) del diccionario. Después itera sobre todos los pares clave-valor.
Objetivo: Dominar operaciones básicas de diccionarios

Ejercicio 4
Análisis de intereses comunes
Crea dos conjuntos A y B de números enteros del 1 al 10 (con algunos valores compartidos). Calcula y muestra: la unión de ambos conjuntos, su intersección, la diferencia A-B, y la diferencia simétrica. Interpreta cada resultado.
Objetivo: Aplicar operaciones matemáticas de conjuntos
"""

print("Ejercicio 1")
libros = ["Manual de algo", "Otro manual", "La biblia", "El lazarillo de tormes", "Don Quijote"]
libros.append("Titanic")
libros.insert(1, "Algun otro libro")
libros.sort()
print(libros)


print("Ejercicio 2")
cords = (12, -5, 8)
x, y, z = cords
print("x:", x, "y:", y, "z:", z)


print("Ejercicio 3")
contactos = {
    "Ana": 30,
    "Luis": 25,
    "Marta": 35
}
contactos["Carlos"] = 28
contactos["Ana"] = 31
print("Nombres:")
for i in contactos:
    print(i)
print("Nombres y edad:")
for i, x in contactos.items():
    print(f"{i}: {x} años")


print("Ejercicio 4")
A = {1, 2, 3, 4, 5, 6}
B = {4, 5, 6, 7, 8, 9}
unionAB = A | B
interseccionAB = A & B
diferenciaAB = A - B
diferencia_simetricaAB = A ^ B
print("Unión:", unionAB)
print("Intersección:", interseccionAB)
print("Diferencia (A - B):", diferenciaAB)
print("Diferencia simétrica:", diferencia_simetricaAB)

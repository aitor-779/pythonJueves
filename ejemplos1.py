alumnos = {"ana", "luis", "marta"}
notas = {7, 8, 3}

resultados = dict(zip(alumnos, notas))
for nombre, nota in resultados.items():
    estado = "aprobado" if nota >= 5 else "reprobado"
    print(f"({nombre}: {nota}, {estado})")



numeros ={1,2,3,3,2} #con los corchetes se eliminan los duplicados
numeros2={2,3,4,5}
A = {1,2}
B = {2,3}
print ("union", A|B)
print ("intersection", A&B)
print ("difference", A-B)
print ("dif. simetrica", A^B)
print(numeros)

lista_con_duplicados =[1,2,3,3,2]
print(lista_con_duplicados)
set(lista_con_duplicados)



persona ={
    'nombre':'ana',
    'edad':22,
    'ciudad':'madrid'
}
print (persona['nombre'])
persona['edad']= 26 #edita
persona["profesion"]="ingeniera" #añade un nuevo campo
del persona['ciudad'] #elimina


coordenadas = (10, 20)
print(coordenadas[0])
colores = ("rojo", "verde", "azul")

numeros = [4, 1, 7, 3]
numeros.sort() #coloca los numeros de mayor a menor
print(numeros)

numeros.append(5) #añade un numero a la lista
print(numeros) #[1, 3, 4, 5, 7]

frutas = ["manzana", "banana", "cereza"]
print(frutas) #imprimira: ["manzana", "banana", "cereza"]
print(frutas[0]) #imprimira: manzana


alumnos= [
    {"nombre": "ana", "nota": "6,5"},
    {"nombre": "luis", "nota": "8,5"},
    {"nombre": "marta", "nota": "9,2"}
]
print (alumnos)
#crea una lista con varios campos a la vez, en vez de ponerlo uno por uno
for alumno in alumnos:
    print(f"{alumno["nombre"]} tiene una nota de {alumno['nota']}")

for numeros in range(1,11): #continue sirve para ignorar todo en el bucle, en este caso si el numero es par vuelve al principio del for y si es par imprime lo siguiente
    if numeros % 2 == 0:
        continue #si el numero es par
    print("numero impar",numeros)


nota=input("dame una nota")
if int(nota) in range(1,11):
    if int(nota)>=5:
        print("aprobado")
    else:
        print("suspenso")
else:
    print("la nota no es valida")



tecla=input("Tecla: ")
match tecla:    #esto hace que de varias posibilidades se escoja solo una, los case es para nombrar cada probabilidad
    case"W"|"w":
        print("Arriba")
    case"A"|"a":
        print("Izquierda")
    case"S"|"s":
        print("Abajo")
    case"D"|"d":
        print("Derecha")
    case _: # espacio y luego barra baja para que sea cualquier otro valor (creo)
        print("Tecla no reconocida")


for i in range (1,6,2): #crea variable "i" con un rango de valores del 1 al 5 (uno menos que el ultimo) y solo coge los numeros de 2 en 2 (el valor del tercer numero de l parentesis
    print (i)




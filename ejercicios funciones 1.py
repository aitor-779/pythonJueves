def calificar(nombre:str,notas:int):
    return calificar

def sumar_todo(*numeros): #el asterisco indica varios
    return sum(numeros)
print(sumar_todo(1,2,3,4,5,6,7,8,9,10))


def mostrar_info(**datos):
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")
mostrar_info(nombre="Ana",
             edad=25,
             ciudad="Palencia")

doble = lambda x: x * 2 #lambda dice que va a haver una variable que har esa operacion, como definir una funcion
print(doble(5))  # Salida: 10

contador = 0
def incrementar():
    global contador
    contador += 1
    incrementar()
    incrementar()
    print(contador)  # 2


print("Ejercicio 1")
#resolucion en clase
punto=(3.5,7.2,-4.8)
x,y,z=punto
def mostrar_coordenadas(x,y,z):
    print(f"x = {x}")
    print(f"y = {y}")
    print(f"z = {z}")
mostrar_coordenadas(x,y,z)


#mi intento
def mostrarCoordenadas(**coords):
    for letra, numero in coords.items():
        print(letra, numero)
print("Coordenadas: ")
mostrarCoordenadas(x=3.5,
                   y=7.2,
                   z=-4.8)

print("Ejercicio 2")
#mi intento (no funciona)
contactos = {"Ana": 25, "Luis": 30, "Marta": 28}
print(contactos)
def editar (**contactos):
    for nombre, edad in contactos.items():
        contactos[nombre] = edad

editar(Pedro=35,
       Ana=26)
print(contactos)
'''
print("Nombres en el directorio:")
print(list(contactos.keys()))  # solo claves

print("\n Detalle completo del directorio:")
for nombre, edad in contactos.items():  # pares clave-valor
    print(f"{nombre}: {edad} años")
'''

#resolucion en clase
contactos = {"Ana": 25, "Luis": 30, "Marta": 28}
def gest_contactos(contactos,**nuevos): #creo que aqui los dos asteriscos indican que se pueden meter varios datos nuevos en esa posicion
    nuevo_contactos = dict(contactos)
    nuevo_contactos.update(nuevos)
    for nombre, edad in nuevo_contactos.items():
        print(f"{nombre}: {edad} años")
gest_contactos(contactos,Javier=30,Victor=50) #aqui es donde aparecen esos varios datos nuevos como javier o victor


print("Ejercicio 3")
#resolucion en clase
def interesesComunes(**kwargs):
    a=kwargs.get(A)
    b=kwargs.get(B)
    union =a/b
    interaccion=a*b
    diferencia=a-b
    diferenciaS=a^b
    return union,interaccion,diferencia,diferenciaS
interesesComunes(A=(1,4,7),B=(1,2,3,7,4))

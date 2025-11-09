numeros = [5,7]
if numeros and all(x > 0 for x in numeros):
    print("lista vacia")
else :
    print("lista llena")



#ESTE ESTA MAL  , al dar ciertos valores o no reconoce que es un triangulo cuando si lo puede ser o dice que algo que no puede ser un triangulo lo es(comprobar con isosceles con valores muy distantes entre si)
a=input("longitud del lado A: ")
b=input("longitud del lado B: ")
c=input("longitud del lado C: ")
if a + b > c and a + c > b and b + c > a:
    # Clasificación del triángulo
    match (a, b, c):
        case (x, y, z) if x == y == z:
            print("Es equilátero.")
        case (x, y, z) if x == y or x == z or y == z:
            print("Es isósceles.")
        case _:
            print("Es escaleno.")
else:
    print("Con estos lados no se puede crear un triangulo")





suma=0
contador=0
print ("Dame un numero")
x=int(input())
while x!=0:
    suma=suma+x
    contador=contador+1
    print("Dame otro numero")
    x=int(input())
print ("Me has dado ",contador," numeros y la suma de ellos es ",suma)
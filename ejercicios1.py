print("ejercicio 9") #PREGUNTAR POR ESTE
nums = [int(x) for x in input("Números separados por espacio: ").split()]
suma = sum(nums)
media = suma / len(nums) if nums else 0
pares = [n for n in nums if n % 2 == 0]
print("Suma:", suma)
print("Media:", media)
print("Pares:", pares)


print ("ejercicio 8")
letra = input("Letra (a-z): ")
nuLet = int(input("Desplazamiento k: "))
if len(letra) == 1 and 'a' <= letra <= 'z':
    pos = ord(letra) - ord('a') #PREGUNTAR POR EL ORD
    nueva_pos = (pos + nuLet) % 26 #PORQUE ES NECESARIO EL RESTO DE LA DIVISON
    cifrada = chr(ord('a') + nueva_pos) #QUE HACE ESTO
    print("Letra cifrada:", cifrada)
else:
    print("Entrada no válida: introduce una sola letra minúscula.")


print ("ejercicio 7")
s = input("Cadena: ") #PREGUNTAR POR LOS BULCES FOR
letras = 0
digitos = 0
for c in s:
    if c.isalpha():
        letras += 1
    elif c.isdigit():
        digitos += 1
        print("Letras:", letras)
        print("Dígitos:", digitos)


print ("ejercicio 6") #preguntar por este
ch = input("Carácter: ")
if len(ch) == 1:
    print("Código ASCII de", ch, ":", ord(ch))
else:
    print("Introduce solo un carácter.")
    code = int(input("Introduce un código ASCII (0-1114111): "))
    print("Carácter correspondiente:", chr(code))


print ("ejercicio 5")
ch = input("Introduce un carácter: ")
if len(ch) != 1:
    print("Debes introducir exactamente un carácter.")
else:
    c = ch.lower()
    if 'a' <= c <= 'z':
        if c in "aeiou":
            print("Es una vocal.")
        else:
            print("Es una consonante.")
    else:
        print("No es una letra.")



print("ejercicio 4")
a = float(input("a: "))
b = float(input("b: "))
c = float(input("c: "))
media = (a + b + c) / 3
print("Media:", media)
print("Máximo:", max(a, b, c))
print("Mínimo:", min(a, b, c))


print ("ejercicio 3") #PREGUNTAR POR ESTE EJERCICIO
n = int(input("Introduce un numero: "))
if n < 2:
    es_primo = False
else:
    es_primo = True
    i = 2
while i * i <= n and es_primo:
    if n % i == 0:
        es_primo = False
        i += 1
print(f"{n} es primo:", es_primo)


print("ejercicio 2")
n = int(input("Introduce un numero de 3 cifras: "))
centenas = n // 100
decenas = (n % 100) // 10
unidades = n % 10
print("Centenas:", centenas)
print("Decenas:", decenas)
print("Unidades:", unidades)


print("ejercicio1")
x = float(input("Introduce un número: "))
doble = 2 * x
mitad = x / 2
redondeado = round(x, 2)#redondea el numero "X" a 2 decimales
print("Doble:", doble)
print("Mitad:", mitad)
print("Redondeado (2 dec):", redondeado)



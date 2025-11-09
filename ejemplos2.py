print("Ejemplo 1")
a =[1,2,3]
b = a
b.append(4)
print(a)
a.append(5)
print(b)
#aqui a "apunta" hacia "1,2,3", asignamos a "b" el valor a donde apuntaba "a" por lo que si cambias desde a o desde b,
#saldra el cambio si imprimes desde el otro
#exactamente es que a y b apuntan el mismo punto de memoria o algo asi


print("Ejemplo 2")
x=[10,20]
y=x
x=[30,40]
print(y)
#aqui y seguiria valiendo "10,20" porque al hacer "y=x"(una asignacion) hacemos que valga eso, y luego apuntamos x a otro valor (30,40)
#por lo que "y" seguiria apuntando a "10,20"


print("Ejemplo 3")
import copy
lista = [[1,2],[3,4]]
copia1 = lista.copy()
copia2 = copy.deepcopy(lista)
lista[0][0] = 99
print(copia1)
print(copia2)
#copia1 cambia el valor porque crea un objeto, lo copia y lo sigue referenciando, como una vista
#copia2 no cambia el valor porque crea otro objeto


print("Ejemplo 4")
a=5
b=a
a+=1
print(a,b)
#aqui da "a=6 b=5" porque los valores numericos (no las listas con valores numericos) son inmutables (no cambian)


#OBJETOS MUTABLES: int,float,str,tuple
#OBJETOS NO MUTABLES: list,dict,set


print("Ejemplo 5")
x="123"
print(x)
print(type(x))
print(int(x)+1)         #imprime el valor 124 como int
print(float(x)+0.5)     #imprime el valor 123.5 como float, si tuviesemos un in en vez de un src, daria error
print(list(x))          #imprime una lista con valores string ['1','2','3']
print(str([1,2,3]))     #imprime una lista [1,2,3]
print(str(list(x)))     #imprime un string con la forma de una lista de x, NO ES UNA LISTA
#en todos estos ejemplos ocurre un casting, el cual cambia el tipo del dato de str a lo que pide


print("Ejemplo 6")
print("Ejercicio 7")

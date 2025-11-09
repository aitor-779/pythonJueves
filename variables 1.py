def contador():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment

c = contador()
print(c())  # 1
print(c())  # 2




contador1 = 0
def incrementar():
    global contador1
    contador1 += 1
incrementar()
incrementar()
print(contador1) # 2

x=10
def f(x):
    print(x)
    x=+1
f(x)
f(x)

#aqui meto la funcion step dentro de make_counter porque si no counter se va a quedar siempre en 0, no aumentaria
#o sea, si no estuviese dentro, al inicializar o llamar a la funcion, se volveria a poner en count=0 en vez de guardarse cada vuelta
#esto pasa porque al llamar a c1, recoge el valor de "return step"
def make_counter():             #global
    count =0  #enclosing        #step
    def step():
        nonlocal count          #local
        count += 1
        print("count",count)
        return count
    return step
c1=make_counter()
print("c1",c1)
print(c1())
print(c1())
print(c1())


def escalar(inicial=1.0):
    factor = inicial
    def aplicar(x):
        return x * factor
    def set_factor(nuevo):
        nonlocal factor
        factor = float(nuevo)
    return aplicar, set_factor

ap, sf = escalar(2.0)
print(ap(10))  # 20.0
sf(3.5)
print(ap(10))  # 35.0


def memo_sum():
    cache = {}
    def suma(a, b):
        if a<b:                #con estos ifs hago que si me dan 2+3 o 3+2 lo reconozca como lo mismo y no lo calcule otra vez
            key = (a, b)
        if b<a:
            key = (b, a)
        if key not in cache:
            cache[key] = a + b
        print(cache)
        return cache[key]
    return suma

s = memo_sum()
print(s(2, 3))
print(s(2, 3))
print(s(5, 6))
print(s(3, 2))




def make_counter():
    count1 =0
    count2 =0
    def step():
        nonlocal count1, count2
        count1 += 1
        count2 += 2
        print("count1",count1)
        print("count2",count2)
        return count1, count2
    return step
c1=make_counter()
print("c1",c1)
print(c1())
print(c1())
print("c1",c1)
print(c1())
print(c1())



def make_counter():             #global
    count =0  #enclosing        #step
    def step():
        nonlocal count          #local
        count += 1
        print("count",count)
        return count
    return step
c1=make_counter() #aqui c1 y c2 son diferentes aunque usen el mismo codigo
c2=make_counter() #puedes llamar 1000 veces a c1 y cuando llames por primera vez a c2 empezara desde 0
print("c1",c1)
print(c1())
print(c1())
print("c1",c2)
print(c2())
print(c2())
print(c2())
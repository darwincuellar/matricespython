def esPar(n):
    if(n%2==0):
        return 1
    else:
        return 0

def SumaDigitos(v):
    ac = 0
    while(v>0):
        d = v % 10
        ac = ac + d
        v = v // 10
    return ac

def InvertirNro(n):
    ac = 0
    while(n>0):
        d = n % 10
        ac = (ac*10) + d
        n = n // 10
    return ac

n = int(input("Ingrese la cant. de Elementos: "))
vector1 =[] # definiendo nuestro vector vacio
for i in range(n):
    num = int(input(f"Ingrese vector[{i+1}]:"))
    vector1.append(num)
print(vector1)

print("Ingresar elementos para el vector2")
vector2 =[] # definiendo nuestro vector vacio
for i in range(n):
    num = int(input(f"Ingrese vector[{i+1}]:"))
    vector2.append(num)
print(vector2)

print("******** SUMA ********")
vectorRes = [] # definir el Vector resultado
for j in range(n):
    sum = vector1[j] + vector2[j]
    vectorRes.append(sum)
print(vectorRes)

print("----------- SUMA DE ELEMENTOS --------")
print(vector2)
ac = 0
for i in range(n):
    ac = ac + vector2[i]
print(f"La suma de todos los elementos es: {ac}")

# [ 12, 8, 35, 16, 21 ] = 32
# 1. promedio
# 2. ordenar de menor a mayor
# 3. suma de los nros. pares
# 4. cantidad de digitos existe en el vector
# 5. invertir cada elemento del vector
# [12,8,35,16,21 ] => [21,8, 53,61,12 ]

print("----------- CANT. ELEMENTOS PARES --------")
print(vector2)
conta = 0
for i in range(n):
    conta = conta + esPar( vector2[i] )
print(f"La cantidad de pares son: {conta}")

print("--- SUMA DE DIGITOS DEL VECTOR ---")
print(vector2)
c = 0
for i in range(n):
    c = c + SumaDigitos(vector2[i])
print(f"Suma de digitos del vector es: {c}")


print("--- INVERTIR CADA ELEMENTO DEL VECTOR ---")
print(vector2)
for i in range(n):
    vector2[i] = InvertirNro(vector2[i])
    
print(vector2)
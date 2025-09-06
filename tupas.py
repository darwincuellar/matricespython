# Crear o definir una tupo inmutable
tupla1 = ( 1, 2, 3,"Hola", 3.1416 )
print(tupla1)

# También se puede definir sin parentesis
tupla2 = 10,20,30,40,50
print(tupla2)

print(tupla1[3]) # "Hola"

print(tupla2[1:4]) # [i:f] donde es intervalo abierto

# len nos permite obtener la longitud
print("Longitud Tupla 1: ",len(tupla1) )

# Concatenar o unir los valores de las tuplas
tupla3 = tupla1 + tupla2
print(tupla3)

# repetir todos los elementos de la tupla 2 o n veces 
tupla4 = tupla2 * 2 # n = 2
print(tupla4) 
print("-------------------")
print(tupla1)
# Verifica si existe "Hola" en la tupla1
print("Hola" in tupla1 ) # True

# Verifica si existe "Holis" en la tupla1
res = "Holis" in tupla1
print( res ) # False

print("---------------------------")
print(tupla4)
cant = tupla4.count(10)
print("Se repite: ", cant)

print("---------------------------")
print(tupla4)
pos = tupla4.index(50)
print("Posición de 50: ", pos)



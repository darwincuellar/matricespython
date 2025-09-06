


lista1 = [1,3,'Hola', True, 15.3]
print(lista1)
print(lista1[2]) # Hola
print(lista1[4]) # 15.3

lista2 = [4,9,False,"Darwin",5.8]
print(lista2[0]) # 4
print(lista2[4]) # 5.8
print(lista2[-1]) # 5.8 => -1 para el último elemento
print(lista2[-2]) # Darwin => -2 penúltimo elemento

print("-------------------------")
# recorrer la lista elemento x elemento
for elemento in lista2:
    print(elemento)

# recorrer en base a la posición
lg = len(lista2)
for i in range(lg):
    print(lista2[i])

print("---- con While ------")
j = 0
while(j<lg):
    print(lista2[j])
    j = j+1

print("*********************************")
print("**** Funciones adicionales *****")
print("*********************************")

# Agregar nuevo elemento a la lista
lista2.append("Cuellar")
lista2.append(3.1416)
lista2.append([1,2,3])
print(lista2)

# Quitar un elemento de la lista
lista2.pop(3)
print("------- Quitar ---------")
print(lista2)

# Unir
print("******** Unión de listas ********")
resultado = lista1 + lista2
print(resultado)

# Eliminar un elemento
print("*******************")
palabras =["Saludos","Hola","Holis","Hellow","alo","Holis","Hi"]
print(palabras)

palabras.remove("Holis")
print(palabras)
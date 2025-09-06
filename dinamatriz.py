f = int(input("Ingresar filas: "))
c = int(input("Ingresar columnas: "))
matriz = []

for i in range(f):
    fila = [0]*c # 0 se repita c veces
    matriz.append(fila)
    # print(fila)
# 1. Llenar la matriz de la sgte. forma
# [  1,  2,  3,  4  ]
# [  5,  6,  7,  8  ]
# [  9,  10, 11, 12 ]
# [ 13,  14, 15, 16 ]
cont = 1
for i in range(f):
    for j in range(c):
        matriz[i][j] = cont
        cont = cont + 1

# 2. Llenar la matriz de la sgte. forma
# [ 16,  15,  14,  13  ]
# [ 12,  11,  10,  09  ]
# [ 08,  07,  06,  05 ]
# [ 04,  03,  02,  01 ]
cont = f*c
for i in range(f):
    for j in range(c):
        matriz[i][j] = cont
        cont = cont - 1

# for i in range(f):
#    for j in range(c):
#        elem = int(input(f"Matriz[{i}][{j}]="))
#        matriz[i][j] = elem
#    # print(matriz[i])
#

# Mostrar los datos de la matriz, una fila debajo de la otra
for fil in matriz:
    print(fil)
    

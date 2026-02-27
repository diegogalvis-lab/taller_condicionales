# programar para evitar si entre 3 numeros saber cual es el mayor 

#librerias
import math

#-----
#input
#-----

print("                               ")
print("       verificar cual de los 3 numeros es el mayor ")
print("                                            ")

A=int(input("digute el valor de A: "))
B=int(input("digute el valor de B: "))
C=int(input("digute el valor de c: "))

#------------
#processing
#-----------

if(A>B):
    if(A>C):
        rta=A
    else:
        rta=C
else:
    if(B>C):
        rta=B
    else:
        rta=c
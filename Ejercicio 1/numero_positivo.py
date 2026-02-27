# programar para verificar si un numero es positivo

# input
print("------------------------------------------------")
print("-----------numero positivo --------------")
print("------------------------------------------------")
x = input(input("Digite un numero:  "))

# processing
if (x>0):
    rta = "POSITIVO"
else:
    rta = "NEGATIVO O CERO"

# output
print("-------------------------------------------------")
print("-----------------Resultado-----------------------")
print("-------------------------------------------------")
print("El numero " + str(x) + " es " + rta)
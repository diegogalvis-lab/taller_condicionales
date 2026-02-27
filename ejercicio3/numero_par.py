# programa para verificar si un numero es par 

# input
print("--------------------------------------------------")
print("-----------numero par/impar-----------------------")
print("--------------------------------------------------")
x =  int(input("dijite un numero:  "))

# processing
mod = x%2
if (mod == 0):
    rta = "PAR"
else:
    rta = "impar"

# output
print("------------------------------------------------")
print("--------------------rusultado-------------------")
print("------------------------------------------------")
print("el numero" + str (x) + " es " + rta)
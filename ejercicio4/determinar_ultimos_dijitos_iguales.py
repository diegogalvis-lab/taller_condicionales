# programar para verificar si los dos ultimos dijitos de un numero son iguales 

# input 
print("--------------------------------------------")
print("------------ultimos dijitos iguales---------")
print("--------------------------------------------")
x = input(input("dijite un numero: "))

# processing
ultimo_dijito = x % 10
penultimo_dijito_= (x//10)%10
if (ultimo_dijito == penultimo_dijito):
    rta = "IGUALES"
else:
    rta = "DIFERENTES"

# output
print("------------------------------------------")
print("---------------resultado------------------")
print("------------------------------------------")
print("el numero ingrsado fue:" + str(x))
print("su ultimo dijito es:" + str(ultimo_dijito))
print("su penultimo dijito es: "  + str(penultimo_dijito_))
print("los dos ultimos dijitos son " + rta)
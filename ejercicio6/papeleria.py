# programar en Python para calcular el precio_venta de un producto
import math

#----------
#processing
#----------

print("------------------------------")
print("-------------calcular el precio de venta de un producto")
print("------------------------------")

pc=int(input("dijite el precio costo del producto "))

#-----------
#processing
#----------

if(pc>3000):
    pv=(pc*0.15)+pc

else:
    if(pc>6000):
        pv=(pc*0.25)+pc

    else:
        pv=pc+500

#----------
#ouput
#----------

print("---------------------------------")
print("------resultados------------")
print("--------------------------------")
print("el precio de venta es: " +str(pv))
print("------------_---------------------------")
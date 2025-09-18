#prog9
#Gael Espinoza Ochoa
ds=("enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre")
num=int(input("ingrese numero del 1 al 12"))
if 1<=num<=12:
    print("El mes es:",ds[num-1])
else:
    print("El numero fuera de rango")
print("Fin del programa")

#prog9
#Gael Espinoza Ochoa
ds=("Lunes","Martes","Miercoles","Jueves","Viernes","Sabado","Domingo")
num=int(input("ingrese numero del 1 al 7"))
if 1<=num<=7:
    print("El dia es:",ds[num-1])
else:
    print("El numero fuera de rango")
print("Fin del programa")
#prog7
#Gael Espinoza Ochoa
print("Venta")
a=int(input("ingresa cantidad"))
precio=int(input("ingrese el precio"))
total=a*precio

if (total>=500):
    des=total*0.20

else:
    des=total*0.10
res=total-des
print("La venta con descuento es de:",res)
print("Fin del Programa")



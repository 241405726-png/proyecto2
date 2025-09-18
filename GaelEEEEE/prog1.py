#prog1
#Gael Espinoza Ochoa
print("Parque de diversiones")
a=int(input("edad"))
b=int(input("boleto"))
if (a>=1) and (a<=12):
    print("Tiene descuento del 50%")
    c=b*0.50
    res = b - c
if (a>=13) and (a<=17):
    print("Tiene descuento del 30%")
    v = b * 0.30
    res = b - v
if (a>= 18) and (a <= 59):
    print("Tiene descuento del 10%")
    n= b * 0.10
    res= b-n
if (a>=60):
    print("Es gratis")
    res = b * 0

print("El resultado es:",res)
print("Fin del Programa")

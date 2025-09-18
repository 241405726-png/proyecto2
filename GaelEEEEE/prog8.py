#prog8
#Gael Espinoza Ochoa
print("sueldo")
sd=float(input("ingresa sueldo diario"))
dt=int(input("ingrese dias trabajados"))
de=input("trabajo dias extras?")
sr=sd*dt

if (de=="si"):
    df = int(input("ingrese dias extras?"))
    se = sd * df
    st = sr + se
    print("sueldo con dias extras", st)


else:
    print("sueldo normal:", sr)


print("Fin del Programa")



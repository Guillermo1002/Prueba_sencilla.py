#Creacion de prueba 1
Nombre=str(input("¿Cual es tu Nombre?: "))
print("Hola", Nombre)
print("¿Sabias que el nombre de", Nombre, "tiene: ", len(Nombre),"letras?.")
Edad=input("¿Que edad tienes?: ")
Edad=int(Edad) #Es entera la edad
print("Tu edad es de", Edad, "años")
print("Y el proximo año tendras", Edad + 1, "años", sep="-")
Altura=float(input("Coloca tu altura en metros: "))
print("Tu Altura en metros es:",Altura, "M")
print("Y en cm es: ", Altura * 100, "Cm")
Ciudad=str(input("¿En que ciudad vives actualmente?"))
print("Tu vives en ", end="")
print("la ciudad de:", Ciudad, sep="-")

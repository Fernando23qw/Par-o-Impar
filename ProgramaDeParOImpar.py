def paroimpar ():
    numero = int(input("Ingrese un número: "))
    if numero % 2 == 0:
        print(f"El número {numero} es par.")
    else:
        print(f"El número {numero} es impar.")

while True:
    paroimpar()
    respuesta = input("¿Deseas poner otro número? (si  /no): ")
    if respuesta != "si":                                        #!= = no iguakl a
        print("¡Gracias por usar el programa! ¡Hasta luego!")
        break
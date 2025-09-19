
from email.policy import default
from math import pi


def ejer1():

    edad = int(input("Ingrese una edad: "))
    
    if (edad < 18):
        print("Menor de edad")

    elif (edad <= 64):
        print("Adulto")

    else:
        print("Adulto mayor")


def ejer2():

    año = int(input("Ingrese un año: "))

    if(año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):

        print("El año es bisiesto")

    else:

        print("El año no es bisiesto")

    if(año % 2 == 0):

        print("El año es par")

    else:

        print("El año es impar")
    

def ejer3():

   monto_soles = float(input("Ingrese monto en soles: "))
   conversion_opcion = int(input("Ingrese la opción de conversión"
                             "\n1. USD"
                             "\n2. EUR"
                             "\nRespuesta: "
                             ))

   match conversion_opcion:

       case 1:

           conversion = round((monto_soles / 3.75),2)
           print(f"El monto convertido es: {conversion} USD" )

       case 2:

           conversion = round((monto_soles / 4.05),2)
           print(f"El monto convertido es: {conversion} EUR")
       
       case _:

           print(f"La opción es incorrecta, vuelva a seleccionar")


def ejer4():
    
    area_opcion = int(input("Ingrese la opción del área solicitada"
                            "\n1. Área del cuadrado"
                            "\n2. Área del rectángulo"
                            "\n3. Área del triángulo"
                            "\n4. Área del círculo"
                            "\nRespuesta: "
                            ))

    match area_opcion:

        case 1:

            longitud = float(input("Ingrese longitud: "))
            area = longitud ** 2
            print(f"El área es: {area}")

        case 2:

            base = float(input("Ingrese base: "))
            altura = float(input("Ingrese altura: "))
            area = base * altura
            print(f"El área es: {area}")

        case 3:

            base = float(input("Ingrese base: "))
            altura = float(input("Ingrese altura: "))
            area = (base * altura) / 2
            print(f"El área es: {area}")

        case 4:

            radio = float(input("Ingrese radio: "))
            area = round(((radio ** 2) * pi),2)
            print(f"El área es: {area}")

        case _:

            print("Valor ingresado incorrecto")

            




ejer4()





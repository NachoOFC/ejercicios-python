opcion = 0
year = 0
while opcion != 3:
    print("(1) Ingresar año ")
    print("(2) Determinar si es o no bisiesto?")
    print("(3) Salir")
    opcion = int(input())
    if opcion == 1:
        year = int(input("Ingrese año "))
        print("(1) Ingresar año ")
        print("(2) Determinar si es o no bisiesto?")
        print("(3) Salir")
        opcion = int(input())
        if opcion == 2:

            if year % 4 != 0:  # no divisible entre 4
                print("No es bisiesto")
            elif year % 4 == 0 and year % 100 != 0:  # divisible entre 4 y no entre 100 
                print("Es bisiesto")
            elif year % 4 == 0 and year % 100 == 0 and year % 400 != 0:  # divisible entre 4 y 10 y no entre 400
                print("No es bisiesto")
            elif year % 4 == 0 and year % 100 == 0 and year % 400 == 0:  # divisible entre 4, 100 y 400
                print("Es bisiesto")
    elif opcion==2:
        print("faltan datos")
    elif opcion == 3:
        print("salir")
    else:
        print("opcion no valida")
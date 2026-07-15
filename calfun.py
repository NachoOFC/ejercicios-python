opcion=0
def menu():
    print("---elija las opciones--")
    print("1-sumar 2 numeros")
    print("2-")
    print("3-")


while opcion !=3:
   
    try:
        menu()
        opcion=int(input(":"))
        if opcion ==1:
            print("ingrese 2 numeros")
            a= int(input(": "))
            b= int(input(": "))
            r=a+b
            print(r)
        elif opcion ==2:
            print("elegiste la opcion 2")
        elif opcion ==3:
            print("saliendo")
            break
        else: print("error")
    except ValueError:
        print("ingresa un caracter")
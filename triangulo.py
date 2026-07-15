import time
import math

def menu(): #funcion menu (sus opciones)
    print("(1)	Ingresar largo de los lados del triangulo,  ")
    print("(2)	calcular el perímetro del triángulo, ")
    print("(3)	calcular el área del triángulo")
    print("(4)	Salir")

def datos():
    print("faltan datos")
       
opcion=0

while opcion !=4 : 

    menu()
    opcion=int(input(":"))

    if opcion== 1 :

        
        print("ingrese 3 lados")
        a=int(input())
        b=int(input())
        c=int(input())

        menu()
        opcion=int(input(":"))

        if opcion==2 :  

            perimetro = a+b+c
            print("el perimetro es", perimetro  )
            time.sleep(2)
        elif opcion==3 :

            s= (a+b+c)/2 #semiperimetro
            h= s*(s-a)*(s-b)*(s-c) #formula de heron
            area = math.sqrt(h) #math.sqrt es para sacar la raiz cuadrada
            print( "el area es ", area )
            time.sleep(2)
    elif opcion == 2   : 
        datos()
        time.sleep(2)
    elif opcion == 3 :
        datos()
        time.sleep(2)
    elif opcion == 4 :
        print("saliendo")
        time.sleep(2)
    else : print("error")
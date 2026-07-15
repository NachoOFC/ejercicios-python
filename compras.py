import time
from os import system
edit=0
lista=[]
l_cantidad=[]
opcion=0
def menu():
    print("")
    print("1- agregar elementos")
    print("2- imprimir los elementos")
    print("3-eliminar un articulo de la lista")
    print("4-editar cantidad ")
    print("5- salir")

while opcion!=5:
    menu()
    opcion=int(input(" : "))

    if opcion==1:
        elemento=input("\ningrese articulos: ")
        cantidad=int(input("cuantos queri: "))
        if elemento in lista:
            print("ya compraste  esto")
        else:
         lista.append(elemento)
         l_cantidad.append(cantidad)
    elif opcion==2:
        for i in range(0,len(lista)):
            print("\n",lista[i],":",l_cantidad[i])
    elif opcion== 3:
        rem=input("\nque elemento deseas remover: " + str(lista)+": ")
        a=lista.index(rem)
        for x in range(0,len(l_cantidad)):
            if x==a:

                lista.remove(lista[x] ) 
                l_cantidad.remove(l_cantidad[x])
    elif opcion==4:
        print("ingrese el indice para editar su cantidad")
        for i in range (0,len(lista)):
            print(i,")",lista[i],"",l_cantidad[i] )
        e=int(input())
        print("ingrese los nuevos valores")
        lista[e]=input()
        l_cantidad[edit]=int(input())   
    elif opcion==5:
        print("saliendo")
        time.sleep(2)
        system("cls")      
    else:
        print("error")
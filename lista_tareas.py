import random
from os import system
from re import A
import time

opcion=0
l_titulo=[]
l_descripcion=[]
l_estado=[]
rand=["realizada ","no realizada"]
def menu():
    print("1- Ingrese titulo y descripcion de la tarea  ")
    print("2- Eliminar Tarea ")
    print("3- Modificar ")
    print("4- Cambiar el estado entre realizado y no realizado")
    print("5- ver si esta realizada o no")
    print("6- Salir ")

while opcion !=6:
    menu()
    opcion=int(input(": "))
    if opcion == 1 :
        titulo=input("como se llama la tarea: ")
        descripcion=input("describe la tarea: ")
        estado=random.choice(rand)
        l_titulo.append(titulo)
        l_descripcion.append(descripcion)
        l_estado.append(estado)
    elif opcion == 2 :
        print("ingrese indice a eliminar")
        for i in range(0,len(l_titulo)):
            print(i,")", l_titulo[i], l_descripcion[i] ,l_estado[i])
        el=int(input(": "))
        l_titulo.pop(el)
        l_descripcion.pop(el)
        l_estado.pop(el)
    elif opcion == 3 :
        print("ingrese indice a modificar")
        for i in range(0,len(l_titulo)):
            print(i,")", l_titulo[i], l_descripcion[i] ,l_estado[i])
        e=int(input(": "))
        l_titulo[e]=input("ingrese nuevo titulo: ")
        l_descripcion[e]=input("ingrese nueva descripcion: ")
    elif opcion == 4 :
        print("ingrese indice para modificar el estado de esa tarea")
        for i in range(0,len(l_titulo)):
            print(i,")", l_titulo[i], l_descripcion[i] ,l_estado[i])
        e=int(input(": "))
        l_estado[e]=input("ingrese nuevo estado de la tarea: ")
    elif opcion ==5:
        print("que tareas queri revisar")
        for i in range(0,len(l_titulo)):
            print(i,")", l_titulo[i], l_descripcion[i])
        e=int(input(": "))
        print(l_estado[e])
    elif opcion == 6:
        print("Saliendo")
        time.sleep(2)
        system('cls')       
    else : print("error")



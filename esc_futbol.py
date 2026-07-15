import random
from os import system

opcion=0
Jugadores = 25
asistencia=[]


def menu():
    print("(1)Identificar numero: ")
    print("(2)Escoger habilididad:  ")
    print("(3) ver la formacion de equipos")
    print("(4)Salir")

def habilidad():
    print("(P) Portero ")    
    print("(D) Defensa  ")
    print("(M) Mediocampista  ")
    print("(DL) Delantero  ")


while Jugadores> 0 :
    menu()
    opcion=int(input("Ingrese su opcion:  "))
    if opcion == 1:
        system("cls")
        numero=int(input("Ingrese Su Numero: "))
        asistencia.append(numero)
        menu()
        opcion=int(input("Ingrese su opcion:  "))
        if opcion==2:
            habilidad()
            habilidad_jugador=int(input("Ingrese Su hablilidad"))
        elif opcion==3:
            rand=random.choice(asistencia)
            print(rand)
        elif opcion==4:
            print("Saliendo")
        else:print("error")
    elif opcion==2:
        print("no ha ingresado su numero")
    if opcion==3:
        print("ingrese otra opcion antes")
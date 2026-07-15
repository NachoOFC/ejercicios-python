from os import system
import time
system("cls")

opcion=0
lista=[]
lista_2=[]
c=0
def menu():
    print("(1) ingresar codigos de placa")
    print("(2) ver infracciones y multas a pagar")
    print("(3) Salir")


while opcion!=3:
    menu()
    opcion=int(input(": "))

    if opcion==1  :
        codigo=input("ingrese codigo de placa: ")
        lista.append(codigo)
        c=c+1
    elif opcion==2 and c!=0 :
        lista_2.clear()
        for a in lista:

            if a  not in lista_2:
                lista_2.append(a)
                print(a, " tiene ",lista.count(a),"infracciones")

                pagar= lista.count(a)*100
                print("debe",pagar)
    elif opcion==2 and c==0:
        print("faltan datos")
    elif opcion==3:
        print("ADIOS")
        time.sleep(1)
        system("cls")
    else:print("error")
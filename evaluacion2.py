import time
from os import system #TODO creo que tambien se debe instalar
import pyautogui as pg #!instalar libreria 
from colorama import Fore, init
from turtle import* 
import turtle
init()
                                   #? Integrantes: Ignacio Perez , Lucas Viveros                                 
     
opcion=0
l_visitante=["lucas","lucas","lucas","lucas"]
l_rut=["2","2","3","3"]
lista=[]
repite=[]

def menu():#funcion menu
    print(Fore.GREEN,"1 - Ingresar  visitante.")
    print(Fore.GREEN,"2 - Ver a todos los  visitantes.")
    print(Fore.GREEN,"3 - Ver los visitantes que han venido más de 4 veces.")
    print(Fore.GREEN,"4 - Buscar un visitante por el rut si ha venido mostrar el nombre y cuantas veces ha entrado")
    print(Fore.GREEN,"5 - Salir")


while opcion!=5:

    while True:
        try:
            menu()#se invoca la funcion menu
            opcion=int(input(Fore.CYAN+": "))
            break
        except ValueError:
            print(Fore.LIGHTRED_EX,"             Error    ")
            print(Fore.RED,"la opcion debe ser de tipo entero")
            time.sleep(0.8)

    if opcion==1:
        visitante=input(Fore.YELLOW+"ingresar nombre: ")
        rut=format(input(Fore.YELLOW+"ingrese rut: "))

        if rut in l_rut and l_visitante not in l_visitante:
            print("ya hay una persona con este rut")
        else:
            l_visitante.append(visitante)
            l_rut.append(rut)
        
    elif opcion==2:
        for i in range(0,len(l_visitante)):
            print(Fore.CYAN,l_visitante[i],"",l_rut[i])

    elif opcion==3: #Ver los visitantes que han venido más de 4 veces. 
        lista = []
        for x in range(0,len(l_visitante)):
            j=l_rut.count(l_rut[x])
            if j>1:  
                if l_rut[x] not in lista:
                    lista.append(l_rut[x])
                    print(Fore.RED,l_visitante[x],Fore.LIGHTRED_EX,"Rut:",Fore.RED,l_rut[x],Fore.LIGHTRED_EX,"ingreso",Fore.MAGENTA,l_rut.count(l_rut[x]),"veces")  
        time.sleep(1)

    elif opcion==4:
        buscar=input("ingrese rut del visitante a buscar: ")

        if buscar in l_rut:
            info=l_rut.index(buscar)
            print(l_visitante[info],"ingreso",l_rut.count(buscar), "veces")
        else:print(Fore.RED,"este usuario no se encuentra")
              
    elif opcion==5: 
        a=pg.confirm ( "seguro que quieres salir",buttons=["si","no"])

        if a=="si"    :
            print("Saliendo")
            time.sleep(2)
            system("cls")
        else: opcion=0
    else: print("error")


b=pg.confirm( "que tal fue la experiencia con este codigo",buttons=["buena","mala"])

if b=="buena":
    pg.alert("ya lo sabia ⋆⋆⋆⋆⋆⋆⋆ toma un dibujito de amongus")
    BODY_COLOR =  'red'
    BODY_SHADOW = ''
    GLASS_COLOR = '#9acedc'
    GLASS_SHADOW = ''

    s = turtle.getscreen()
    t = turtle.Turtle()

    def body():
        """ draws the body """
        t.pensize(20)
        t.speed(10)

        t.fillcolor(BODY_COLOR)
        t.begin_fill()

        # right side
        t.right(90)
        t.forward(50)
        t.right(180)
        t.circle(40, -180)
        t.right(180)
        t.forward(200)

        # head curve
        t.right(180)
        t.circle(100, -180)

        # left side
        t.backward(20)
        t.left(15)
        t.circle(500, -20)
        t.backward(20)

        #t.backward(200)
        t.circle(40, -180)
        #t.right(90)
        t.left(7)
        t.backward(50)

        # hip
        t.up()
        t.left(90)
        t.forward(10)
        t.right(90)
        t.down()
        #t.right(180)
        #t.circle(25, -180)
        t.right(240)
        t.circle(50, -70)

        t.end_fill()


    def glass():
        t.up()
        #t.right(180)
        t.right(230)
        t.forward(100)
        t.left(90)
        t.forward(20)
        t.right(90)

        t.down()
        t.fillcolor(GLASS_COLOR)
        t.begin_fill()

        t.right(150)
        t.circle(90, -55)

        t.right(180)
        t.forward(1)
        t.right(180)
        t.circle(10, -65)
        t.right(180)
        t.forward(110)
        t.right(180)
        
        #t.right(180)
        t.circle(50, -190)
        t.right(170)
        t.forward(80)

        t.right(180)
        t.circle(45, -30)

        t.end_fill()

    def backpack():
        t.up()
        t.right(60)
        t.forward(100)
        t.right(90)
        t.forward(75)

        t.fillcolor(BODY_COLOR)
        t.begin_fill()

        t.down()
        t.forward(30)
        t.right(255)

        t.circle(300, -30)
        t.right(260)
        t.forward(30)

        t.end_fill()


    body()
    glass()
    backpack()

    t.screen.exitonclick()

else: 
    pg.alert("ok quizas un virus te haga reflexionar")
    speed(0.1)
    color("green")
    bgcolor("black")
    c = 200
    while c > 0 :
        left(c) #izquierda
        forward(c*1)
        c = c - 1
    exitonclick()
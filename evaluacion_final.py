import time
from os import system
import pyautogui as pg
import turtle
import random
from colorama import Fore, init
init()
#?Ignacio Perez , George Sanhuesa

def menu():
    print(Fore.YELLOW,"1- Ingresar valor hora")
    print(Fore.YELLOW,"2- Ingresar trabajador y sus horas trabajadas ")
    print(Fore.YELLOW,"3- Mostrar listado de los trabajadores y sus sueldos ")
    print(Fore.YELLOW,"4- Mostrar un listado de los trabajadores que tienen hora semana noche ")
    print(Fore.YELLOW,"5- Mostrar el trabajador que tiene mas hora semana dia")
    print(Fore.YELLOW,"6- Mostrar el trabajador que tiene mas horas fin de semana noche ")
    print(Fore.YELLOW,"7- Salir ")

def validacion(mensaje,mensaje_error= "Por favor ingrese un numero entero"):
    leido = False
    num = 0
    while not leido:
        try:
            num = int(input(Fore.GREEN+mensaje))
            leido = True
        except ValueError:
            print(Fore.LIGHTRED_EX +mensaje_error)    
    return num

def agregar_a_listas():
    horas_dias.append(hora_dia)
    horas_noches.append(hora_noche)
    findesemana_dias.append(findesemana_dia)
    findesemana_noches.append(findesemana_noche)


opcion=0
trabajadores=[]
horas_dias=[]
horas_noches=[]
findesemana_dias=[]
findesemana_noches=[]
lista_sueldos=[]
repetidos2=[]


while opcion!=7:

    try:
        menu()#invoco la funcion menu
        opcion=validacion(": ")
        if opcion==1:
            hora=validacion("ingrese valor hora: ")
        elif opcion==2:
            trabajador=input("ingrese nombre del trabajador: ")
            trabajadores.append(trabajador)
            hora_dia=validacion("ingrese horas trabajadas semana dia : " )
            hora_noche=validacion("ingrese horas trabajadas semana noche : " )
            findesemana_dia=validacion("ingrese horas trabajadas finde semana dia : " )
            findesemana_noche=validacion("ingrese horas trabajadas finde semana noche : " )
            agregar_a_listas()
            sueldo=(hora_dia*hora)+(hora_noche*hora*1.5)+(findesemana_dia*hora*2)+(findesemana_noche*hora*2.5)
            lista_sueldos.append(int(sueldo))   
        elif opcion==3:
            for i in range (0, len(trabajadores)):
                print(Fore.MAGENTA ,trabajadores[i],Fore.LIGHTBLUE_EX,"su sueldo es",Fore.MAGENTA,lista_sueldos[i])
        elif opcion==4:
            for i in range (0, len(trabajadores)):
                if horas_noches[i]>0:
                    print(Fore.BLUE,trabajadores[i],Fore.LIGHTMAGENTA_EX,"horas de noche: ",Fore.BLUE ,horas_noches[i])
        elif opcion==5:
            for i in range (0, len(horas_dias)):
                maximo_dias=(max(horas_dias))
                if horas_dias[i]==maximo_dias:
                    print(Fore.GREEN,trabajadores[i],Fore.LIGHTRED_EX," horas semana dia trabajadas: ",Fore.GREEN,horas_dias[i])  
  
        elif opcion==6:
            for i in range (0, len(findesemana_noches)):
                maximo=max(findesemana_noches)
                if findesemana_noches[i]==maximo:
                    print(Fore.CYAN,trabajadores[i],Fore.BLACK," horas finde semana noche trabajadas: ",Fore.CYAN,findesemana_noches[i])
        elif opcion==7:
            print("Saliendo..")
            time.sleep(1.2)
            system("cls")
        else: print("opcion no valida")
    except NameError: 
        print(Fore.RED,"hay una variable que no ha sido definida intentelo otra vez")
        time.sleep(2.8)
        system("cls")


jugar=pg.confirm( "y esto fue el codigo, deseas jugar algo??",buttons=["si","no"])

if jugar=="si":
    #creacion de la ventana
    ventana= turtle.Screen()
    ventana.title('Juego snake')
    ventana.bgcolor('black')
    ventana.setup(width=600, height=600)

    #limite ventan
    barrera = turtle.Turtle()
    barrera.goto(-300,240)
    barrera.pensize(2)
    barrera.pencolor("white")
    barrera.speed(2)
    barrera.goto(300, 240)
    barrera.hideturtle()

    #Funcion creacion elementos(tortugas)                                     
    def creacion_elemento(forma,color): 
        elemento = turtle.Turtle()
        elemento.speed(0)
        elemento.penup()#para no dejar marca  
        elemento.shape(forma) 
        elemento.color(color)
        elemento.goto(0,0) #posision
        return elemento

    #crear elementos
    cabeza = creacion_elemento("square","blue")
    cabeza.direccion = "quieta"
    comida = creacion_elemento("circle","red")
    comida.goto(0,90)#pocicion ara que la comida no aparesca encima
    #creacion texto (puntaje)
    texto = creacion_elemento(None,"white")
    texto.hideturtle()
    texto.goto(0,260)
    texto.write("puntaje: 0  mejor puntaje : 0", align="center", font=("Courirer",20,"normal"))
    #funciones
    def arriba():
        cabeza.direccion = "arriba"
    def abajo():
        cabeza.direccion = "abajo"
    def izquierda():
        cabeza.direccion = "izquierda"
    def derecha():
        cabeza.direccion = "derecha"


    #TECLADO
    ventana.listen()
    ventana.onkeypress(arriba,"Up")
    ventana.onkeypress(abajo,"Down")
    ventana.onkeypress(izquierda,"Left")
    ventana.onkeypress(derecha,"Right")

    #movimiento
    def movimiento():
        #movimiento vertical
        if cabeza.direccion == "arriba" :
            y = cabeza.ycor()
            cabeza.sety(y+20) #le aumentamos 20 pixeles
        if cabeza.direccion == "abajo" :
            y=cabeza.ycor()
            cabeza.sety(y-20)
        #movimiento horizontal
        if cabeza.direccion == "izquierda" :
            x = cabeza.xcor()
            cabeza.setx(x-20)
        if cabeza.direccion == "derecha":
            x = cabeza.xcor()
            cabeza.setx(x+20)

        

    partes=[]

    cabeza=cabeza
    comida=comida
    texto=texto

    #variables puntaje
    puntaje = 0
    mejor_puntaje = 0

    #funcion game_over
    def game_over():
        time.sleep(1)
        cabeza.goto(0,0)
        cabeza.direccion = "quieta"
        for i in partes:
            i.hideturtle()
        partes.clear()
        texto.clear()
        texto.write("puntaje:{}  mejor puntaje : {}".format(puntaje,mejor_puntaje) ,
                    align="center", font=("Courirer",20,"normal"))

        

    while True :
        #actualizacion ventana 
        ventana.update()

        #choque bordes
        if cabeza.xcor() > 280 or cabeza.xcor() < -280 or cabeza.ycor() > 220 or cabeza.ycor() < -280 :
            puntaje=0
            game_over()

        #colision comida
        if cabeza.distance(comida) < 20:
            x= random.randint(-14,14)
            y= random.randint(-14,10)
            comida.goto(x*20 , y*20)
            #colores
            if len(partes)%2 == 0 :
                colores = "yellow"
            else:
                colores= "blue"

            nueva_parte= creacion_elemento("square",colores)
            nueva_parte.direccion = "quieta"
            partes.append(nueva_parte)

            #aumentar puntaje
            puntaje+=1
            if puntaje > mejor_puntaje:
                mejor_puntaje = puntaje
            texto.clear()
            texto.write("puntaje:{}  mejor puntaje : {}".format(puntaje,mejor_puntaje) ,
                        align="center", font=("Courirer",20,"normal"))


        #movimiento partes
        partes_totales = len(partes)
        for i in range (partes_totales -1, 0 ,-1) :
            x = partes[i-1].xcor()
            y = partes[i-1].ycor()
            partes[i].goto(x, y)

        if partes_totales > 0:
            x = cabeza.xcor()
            y = cabeza.ycor()
            partes[0].goto(x , y)


        #llamar al movimiento
        movimiento()

        #colision cuerpo snake
        for i in partes:
            if i.distance(cabeza) < 20:
                puntaje=0 
                game_over()



        #retardo
        time.sleep(0.05)
else: pg.alert("bueno adios")
import random
from os import system
lst_nombres=[]#Lista nombrese
lst_hrs_sem_dia=[]#lista hora sem dia
lst_hrs_sem_noche=[]#lista hora sem noche
lst_hrs_finsem_dia=[]#lista hora finsem dia
lst_hrs_finsem_noche=[]#lista hora finsem noche
lst_sueldo=[]
opcion = 0

def validar_entero(mensaje,mensaje_error= "Por favor ingrese un numero entero"):
    leido = False
    numero = 0
    while not leido:
        try:
            numero = int(input(mensaje))
            leido = True
        except ValueError:
            print(mensaje_error)    
    return numero

def calculos():
    calculos_dias=valor_por_hora*hrs_sem_dia
    calculos_noches=valor_por_hora*hrs_sem_noche*1.5
    calculos_diasF=valor_por_hora*hrs_finsem_dia*2
    calculos_nochesF=valor_por_hora*hrs_finsem_noche*2.5
    resultado_calculos=calculos_dias+calculos_noches+calculos_diasF+calculos_nochesF
    return resultado_calculos

while opcion !=7:
    print(" (1) ingresar valor hora")
    print(" (2) ingresar trabajador y sus horas trabajadas")
    print(" (3) listado de trabajadores y sus sueldos")#foto en wsp tabla
    print(" (4) listado de los trabajadores que tienen Hora semana noche  ")
    print(" (5) trabajador que tiene mas Hora semana día")
    print(" (6) trabajador que tiene mas Hora de fin de semana noche")
    print(" (7) salir")
    opcion = int(input("Seleccione una opcion:"))
    if opcion == 1:
        valor_por_hora = validar_entero("Valor por Hr :")
        print("Valor =",valor_por_hora)

    elif opcion == 2:
        print("--- ingresar trabajador ---")

        nombres= input("nombres:")
        lst_nombres.append(nombres)

        hrs_sem_dia = validar_entero("¿Cuantas horas ha trabajado de semana dia? :")
        lst_hrs_sem_dia.append(hrs_sem_dia)

        hrs_sem_noche = validar_entero("¿Cuantas horas ha trabajado de semana noche? :")    
        lst_hrs_sem_noche.append(hrs_sem_noche)   

        hrs_finsem_dia = validar_entero("¿Cuantas horas ha trabajado en fin de semana dia? :")    
        lst_hrs_finsem_dia.append(hrs_finsem_dia)

        hrs_finsem_noche = validar_entero("¿Cuantas horas ha trabajado en fin de semana noche? :")    
        lst_hrs_finsem_noche.append(hrs_finsem_noche)
        try:
            sueldo=calculos()
            lst_sueldo.append(int(sueldo))
        except NameError :
            print("valor por hora no ha sido definida por favor intente otra vez ")


    #LA OPCION 3 es: listado de trabajadores y sus sueldos
    elif opcion == 3:
        print( "  N°   Nombres  Sueldos")
        for i in range(0,len(lst_nombres)):
            print("[", i, "] (",lst_nombres[i] ,") ,(",lst_sueldo[i],")")

    elif opcion == 4:
        print(" Los que trabajan semana noches son: ")
        for i in range(0,len(lst_nombres)):
            if lst_hrs_sem_noche[i]>0:
                print("[", i, "] (",lst_nombres[i] ,") ,trabajo",(lst_hrs_sem_noche[i]),"horas")

    elif opcion == 5:
        print("Trabajador/es con mas horas semana dia: ")

        for i in range(0,len(lst_nombres)):
            el_mejor=max(lst_hrs_sem_dia)
            if el_mejor==lst_hrs_sem_dia[i]:    
                print("[", i, "] (",lst_nombres[i] ,") ,trabajo",(lst_hrs_sem_dia[i]),"horas")

    elif opcion == 6: 
        print("Trabajador/es con mas horas Fin de semana noche: ")

        for i in range(0,len(lst_nombres)):
            el_mejor_noche=max(lst_hrs_finsem_noche)
            if el_mejor_noche==lst_hrs_finsem_noche[i]:    
                print("[", i, "] (",lst_nombres[i] ,") ,trabajo",(lst_hrs_finsem_noche[i]),"horas")
    
    elif opcion == 7 :
        print("Saliendo..")
        system("cls")

        



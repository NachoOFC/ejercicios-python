#Luciano Moreno
lista_de_trabajadores=[]
horas_semana_dia=[]
horas_semana_noche=[]
horas_finde_dia=[]
horas_finde_noche=[]
lista_de_sueldos=[]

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

def menu():
    print(" 1- ingresar valor hora")
    print(" 2- ingresar trabajador y sus horas trabajadas")
    print(" 3- listado de trabajadores y sus sueldos")
    print(" 4- listado de los trabajadores que tienen Hora semana noche  ")
    print(" 5- trabajador que tiene mas Hora semana día")
    print(" 6- trabajador que tiene mas Hora de fin de semana noche")
    print(" 7- Salir")

    

while opcion !=7:
    menu()
    opcion = validar_entero("Seleccione una opcion:")
    if opcion == 1:
        valor_por_hora = validar_entero("Valor por Hr :")
        print("Valor =",valor_por_hora)

    elif opcion == 2:
        print("--- ingresar trabajador ---")

        nombres= input("nombres:")
        lista_de_trabajadores.append(nombres)

        hrs_sem_dia = validar_entero("¿Cuantas horas ha trabajado de semana dia? :")
        horas_semana_dia.append(hrs_sem_dia)

        hrs_sem_noche = validar_entero("¿Cuantas horas ha trabajado de semana noche? :")    
        horas_semana_noche.append(hrs_sem_noche)   

        hrs_finsem_dia = validar_entero("¿Cuantas horas ha trabajado en fin de semana dia? :")    
        horas_finde_dia.append(hrs_finsem_dia)

        hrs_finsem_noche = validar_entero("¿Cuantas horas ha trabajado en fin de semana noche? :")    
        horas_finde_noche.append(hrs_finsem_noche)
        try:
            valor_dias=valor_por_hora*hrs_sem_dia
            valor_noches=valor_por_hora*hrs_sem_noche*1.5
            valor_diasF=valor_por_hora*hrs_finsem_dia*2
            valor_nochesF=valor_por_hora*hrs_finsem_noche*2.5
            sueldo=valor_dias+valor_noches+valor_diasF+valor_nochesF
            lista_de_sueldos.append(int(sueldo))
        except NameError :
            print("ingrese opcion 1 antes o no se podran hacer los calculos ya que la variable hora no existe ")

    elif opcion == 3:
        for i in range(0,len(lista_de_trabajadores)):
            print(lista_de_trabajadores[i] ," su sueldo es",lista_de_sueldos[i])

    elif opcion == 4:
        for i in range(0,len(lista_de_trabajadores)):
            if horas_semana_noche[i]>0:
                print(lista_de_trabajadores[i] ,"trabajo de noche , horas trabajadas :",(horas_semana_noche[i]))

    elif opcion == 5:
        for i in range(0,len(lista_de_trabajadores)):
            indice=horas_semana_dia.index(max(horas_semana_dia))
            if horas_semana_dia[i]==horas_semana_dia[indice]:    
                print(lista_de_trabajadores[i] ,"horas trabajadas : ",(horas_semana_dia[i]))

    elif opcion == 6: 
        print("Trabajador/es con mas horas Fin de semana noche: ")

        for i in range(0,len(lista_de_trabajadores)):
            indice2=horas_finde_noche.index(max(horas_finde_noche))
            if horas_finde_noche[i]==horas_finde_noche[indice2]:    
                print(lista_de_trabajadores[i] ,"horas trabajadas: ",(horas_finde_noche[i]))
    
    elif opcion == 7 :
        print("Saliendo de programa ")
        print("ADIOS")
    else: print("opcion no valida")
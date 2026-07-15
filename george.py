repetidos=[]
lista_nombres=["lucas","lucas","lucas","lucas"]
lista_ruts=["3","3","2","2"]



eleccion=0
while eleccion!=5:
    print("1 - Ingresar  visitante y rut.")
    print("2 - Ver a todos los  visitantes con su rut.")
    print("3 - Ver los visitantes que han venido más de 4 veces.")
    print("4 - encontrar un visitante por el rut si ha venido mostrar el nombre y cuantas veces ha entrado")
    print("5 - Salir")
    eleccion=int(input(": "))
        

    if eleccion==1:
        nombre=input("ingresar nombre: ")
        rut=input("ingresar rut: ")

        if rut in lista_ruts and lista_nombres not in lista_nombres:
            print("esta persona ya se encuentra ")
        else:
            lista_nombres.append(nombre)
            lista_ruts.append(rut)    
    elif eleccion==2:
        for i in range(0,len(lista_nombres)):
            print(str(i)+")" + str(lista_nombres[i])+" "+str(lista_ruts[i]))

    elif eleccion==3: 
        repetidos = []
        for i in range(0,len(lista_nombres)):
            contador=lista_ruts.count(lista_ruts[i])
            if contador>4:
                if lista_ruts[i] not in repetidos:
                    repetidos.append(lista_ruts[i])
                    print("el visitante "+str(lista_nombres[i])+" Rut: "+str(lista_ruts[i])+" ingreso "+str(lista_ruts.count(lista_ruts[i]))+" veces")  
    elif eleccion==4:
        encontrar=input("ingrese rut del visitante a encontrar: ")

        if encontrar not in lista_ruts:
            print("el rut ingresado no se enncuentra")
        else:
            indice=lista_ruts.index(encontrar)
            print("el rut: "+str(encontrar)+" es de el visitante "+str(lista_nombres[indice])+" y ha ingresado "+str(lista_ruts.count(encontrar)), "veces")   
    elif eleccion==5: 
        print("Usted ah salido")
        print("fin del programa")
    else: print("Este numero no es valido intente otra vez")
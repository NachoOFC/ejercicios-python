opcion=0
votantes=[]
conteo=[]

def menu():
    print("(1)registrarse")
    print("(2)votar")
    print("(3)ver resultados ")
    print("(4)Salir")

while opcion!=4:

    menu()
    opcion=int(input("ingrese una opcion: "))

    if opcion==1:
        registro=int(input("registre su numero: "))
        if registro in votantes:
            print("ya esta en la lista \n")
        else:votantes.append(registro)
        
    elif opcion==2:
        votacion=int(input("por quien desea votar: "+str(votantes)+" : "))
        if votacion not in votantes:
            print("esta persona no se encuentra en la lista")
        else:conteo.append(votacion)
    elif opcion==3:
        mitad=int(len(conteo)/2)    #len cuenta la cantidad de elementos en la lista
        resultado=max(set(conteo), key=conteo.count) #set para establecer la lista, retorna la llave que mas se repite.
        cantidad_ganador=conteo.count(resultado) #cantidad de vortos del ganador.

        if cantidad_ganador>mitad:
            print("el ganador es "+str(resultado))
        else: 
            print("la persona con mas votaciones fue "+str(resultado)+
            " pero su cantidad de votos no supera la mitad, votos= "+str(cantidad_ganador))
    elif opcion==4:
        print("ADIOS")
    else:print("ERROR")   

print(mitad)
print(resultado)


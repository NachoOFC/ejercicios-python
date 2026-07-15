opcion=0
l_equipo=[]
l_puntos=[]

def menu():
    print("1- ingresar equipo y puntos")
    print("2- Modificatr puntaje")
    print("3- Eliminar equipo")
    print("4- Ver tabla de pociciones (de mayor a menor)")
    print("5- ver 3 primeros lugares")
    print("6- salir ")


def buble(l_puntos):
    for x in range(len(l_puntos)-1,0,-1):
        for i in range(x):
            if l_puntos[i]<l_puntos[i+1] : #intercambio
                t=l_puntos[i]
                l_puntos[i]=l_puntos[i+1]
                l_puntos[i+1]=t

                t_e=l_equipo[i]
                l_equipo[i]=l_equipo[i+1]
                l_equipo[i+1]=t_e



while opcion !=6:
    menu()
    opcion=int(input(": "))
    if opcion==1:
        equipo=input("ingrese equipo: ")
        l_equipo.append(equipo)
        puntos=int(input("ingrese puntos: "))
        l_puntos.append(puntos)
    elif opcion == 2: 
        print("seleccione equipo para editar puntaje")
        for i in range(0,len(l_equipo)):
            print(i,"",l_equipo[i],"",l_puntos[i])
        indice_editar=int(input(": "))
        nueva_cantidad=int(input("ingrese nueva cantidad"))
        l_equipo[indice_editar]=nueva_cantidad
    elif opcion==3:
        print("ingrese equipo a eliminar")
        for i in range(0,len(l_equipo)):
            print(i,"",l_equipo[i],"",l_puntos[i])
        indice_editar=int(input(": "))
        l_equipo.pop(indice_editar)
        l_puntos.pop(indice_editar)
    elif opcion==4:
        for i in range(0,len(l_equipo)):
            print(i,"",l_equipo[i],"",l_puntos[i])
        buble(l_puntos)
        print("")
        for o in range(0,len(l_equipo)):
            print("ordenados ",o,"",l_equipo[o],"",l_puntos[o])
    elif opcion==5:
        for i in range(0,len(l_equipo)):
            print(i,"",l_equipo[i],"",l_puntos[i])
        buble(l_puntos)
        print("los 3 primeros son ")
        for o in range(3):
            print(o,"",l_equipo[o],"",l_puntos[o])
    elif opcion==6:
        print("saliendo")
    else: print("error")

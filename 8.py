pan= 850
cafe= 900
empanada=1200
opcion=0
r=0
e=0
c=0
p=0
a=1
lista_pan= [ ]
lista_cafe= [ ]
lista_empanada= [ ]
total_empanada=0
total_cafe=0
total_pan=0
def menu():
    print("1-pan")
    print("2-cafe")
    print("3-empanada")
    print("4-pagar y salir")

while opcion!=4:
    

    menu()
    opcion=int(input("ingrese una opcion "))
    
    
    if opcion == 1 or opcion==2 or opcion==3 or opcion==4 and a!=1 :

        if opcion== 1:
            p=int(input("cuantos panes queri "))
            p=p*pan
            lista_pan.append(p)
            total_pan=sum(lista_pan)
        elif opcion == 2:
            c=int(input("cuantos cafe oe "))
            c=c*cafe
            lista_cafe.append(c)
            total_cafe=sum(lista_cafe)
        elif opcion == 3 :
           e=int(input("cuantas empana "))
           e=e*empanada
           lista_empanada.append(e)
           total_empanada=sum(lista_empanada)
        elif  opcion == 4  and a!=1 :
            r=total_empanada+total_cafe+total_pan
            print("el total a pagar es :",r)
        else :print("no valido")


        

        a=a+1
    elif opcion==4 and a==1:
     print("no haz comprado nada")
    else: print("no valido")
            

            
        


        



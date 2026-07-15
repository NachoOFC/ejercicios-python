opcion = 0
dinero_disponible = 0
lista_articulos_nombre = []
lista_articulos_precio = []

while opcion != 4:
    print("1= Ingrese dinero disponible ")
    print("2= Ingrese articulos que pueden ser comprados")
    print("3= Mostrar cuantos pueden ser compados")
    print("4= SALIR")
    opcion = int(input())
    if opcion == 1:
        dinero_disponible = int(input("Ingrese dinero:"))
    elif opcion == 2:
        nom_articulo = input("Ingrese Nonmbre articulo:")
        precio_articulo = int(input("Ingrese precio articulo:"))
        lista_articulos_nombre.append(nom_articulo)
        lista_articulos_precio.append(precio_articulo)
        print(lista_articulos_nombre)
        print(lista_articulos_precio)
    elif opcion == 3:
        for i in range(0, len(lista_articulos_nombre)):
            cantidad = dinero_disponible / lista_articulos_precio[i]
            print (lista_articulos_nombre[i] + " : " + str(cantidad))
    elif opcion == 4:
        print("SALIR")
    else:
        print("Opcionn no valida")
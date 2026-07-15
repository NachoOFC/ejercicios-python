print("ingrese una fecha con numeros")
dia=int(input())
mes=int(input())
año=int(input())

if mes>12 or dia>31:
    print("error")

if mes==1:
    mes="enero"
elif mes == 2:
    mes = "febrero"
elif mes == 3:
    mes = "Marzo"
elif mes == 4:
    mes = "Abril"
elif mes == 5:
    mes = "Mayo"
elif mes == 6:
    mes = "Junio"
elif mes == 7:
    mes = "Julio"
elif mes == 8:
    mes = "Agosto"
elif mes == 9:
    mes = "Septiembre"
elif mes == 10:
    mes = "Octubre"
elif mes == 11:
    mes = "Noviembre"
elif mes == 12:
    mes = "Diciembre"


print("la fecha es el", dia ,"de",mes,"del año",año)






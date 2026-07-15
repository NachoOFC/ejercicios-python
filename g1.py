def limpiar ():
    cedula.remove(numero_de_cedula)
    cantidad_boletos.remove(boletos)
    cantidad_disponible=cantidad_disponible+boletos


cantidad_disponible=10
cedula=[]
cantidad_boletos=[]


while cantidad_disponible>0:

    numero_de_cedula=int(input("inserte numero de cedula: "))
    cedula.append(numero_de_cedula)#todas las cedulas ingresadas se agregaran a esta lista con (append)
    cedula.count(numero_de_cedula)#para contar las cedulas que se repitan

    boletos=int(input("cuantos boletos quieres: "))
    cantidad_boletos.append(boletos)

    if boletos>cantidad_disponible:
        print("lo sentimos no quedan boletos suficientes",boletos,cantidad_disponible)
        cedula.remove(numero_de_cedula)
        cantidad_boletos.remove(boletos)
        cantidad_disponible=cantidad_disponible+boletos

        
    cantidad_disponible=cantidad_disponible-boletos

    if cedula.count(numero_de_cedula)>1: #si una cedula se repite , la venta se rechazara 
        print("venta rechazada" ) 
        cedula.remove(numero_de_cedula) #se removera la cedula ya que se cancela esta venta
        cantidad_boletos.remove(boletos)#tambien se remueven los boletos
        cantidad_disponible=cantidad_disponible+boletos#la cantidad disponible se recupera

    if boletos>4:
        print("no puedes comprar mas de 4 boletos")
        cedula.remove(numero_de_cedula)
        cantidad_boletos.remove(boletos)
        cantidad_disponible=cantidad_disponible+boletos


print("las cedulas:",cedula)
print("los boletos comprados",cantidad_boletos)
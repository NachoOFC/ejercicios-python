cantidad=int(input("ingrese cantidad de objetos: "))
lista=[]
sobre_p=[]

for i in range(cantidad):
    peso=int(input("ingrese peso: "))
    lista.append(peso)

    maxi=max(lista)
    mini=min(lista)
    promedio=int(sum(lista)/cantidad)
    
    
    if peso>promedio:
      sobre_p.append(peso)


print("el maximo es",maxi,"el minimo",mini)
print("el promedio es",promedio)
print("los que estan por encima del promedio son",sobre_p)


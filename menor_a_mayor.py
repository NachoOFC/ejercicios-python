print("ingrese 5 numeros: ")
lista=[ ]

for i in range (5):
    
    numeros=int(input())
    lista.append(numeros)
    

print ("los numeros son",lista)
ordenados=sorted(lista)
print("los numeros de forma ordenada son",ordenados)



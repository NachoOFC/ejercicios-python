a=1
b=1001
lista_par= [ ]
lista_impar= [ ]

for i in range(a,b):
    
    if i%2==0 :
        lista_par.append(i)
    else: lista_impar.append(i)
        
r_p=sum(lista_par)
r_i=sum(lista_impar)

print("la suma de los pares es",r_p)
print("la suma de los impares es",r_i)

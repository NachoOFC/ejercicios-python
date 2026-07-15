a=int(input("ingrese un numero "))
b=int(input("ingrese otro numero "))
v_a=a
v_b=b
lista= [ ]


for i in range(a,b):
    if i%2==0 and i!=v_a:
        print (i)
        lista.append(i)

for i in range(b,a):
    if i%2==0 and i!=v_b:
        print (i)
        lista.append(i)

suma=sum(lista)
print("la suma es",suma)
        

   
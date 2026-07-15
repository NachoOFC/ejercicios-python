#11.	Desarrolle un algoritmo que permita leer 5 números y mostrarlos  ordenados de menor a mayor.


print("ingrese 5 numero")
a=int(input())
b=int(input())
c=int(input())
d=int(input())
e=int(input())


if  a<b<c<d<e :
    print (a,b,c,d,e)
elif a<b<c<e<d :
    print(a,b,c,e,d)
elif a<b<e<c<d :
    print(a,b,e,c,d)
elif a<e<b<c<d : 
    print(a,e,b,c,d)
elif e<a<b<c<d :
    print (e,a,b,c,d)
elif a<b<d<c<e : 
    print(a,b,d,c,e)
elif a<d<b<c<e :
    print(a,d,b,c,e)
elif d<a<b<c<e :
    print(d,a,b,c,e)
elif a<b<d<e<c :
    print(a,b,d,e,c)
elif a<c<b<d<e :
    print(a,c,b,d,e)
elif c<a<b<d<e :
    print(c,a,b,d,e) 
elif a<c<d<e<b :
    print(a,c,d,e,b)
elif a<c<d<b<e :
    print(a,c,d,b,e)
elif b<a<c<d<e:
    print(b,a,c,d,e)
elif b<a<c<e<d :
    print(b,a,c,e,d) 
elif b<a<e<c<d:
    print(b,a,e,c,d)
elif b<c<a<d<e :
    print(b,c,a,d,e)   
 








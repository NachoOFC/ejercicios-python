n=int(input("ingrese numero "))
v_n=n-1
d=n-1 #desacumulador
for i in range (v_n):
    n=n*d
    d=d-1
    
print(n)
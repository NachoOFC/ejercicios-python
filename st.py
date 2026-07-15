a=int(input("ingrese numero "))
b=int(input("ingrese otro "))
r=0
c=1
#variables iniciales
v_a=a  #contantes
v_b=b  


if a<=b  :
    
    while c<b  :
    
       
        c=c+1
        a=a+v_a #acumulador
        r=a
        
else:
    
    while c<a:
   
        
        c=c+1
        b=b+v_b  #acumulador 
        r=b
        
print(r)
import numpy as np
import math

cantidad=int(input("cuantos numeros desea ingresar "))
lista=[ ] 

for i in range (cantidad):
    numero=int(input("ingrese un numero "))
    lista.append(numero)
    



mult=np.prod(lista)
MedG=math.sqrt(mult)       #MedG = raizcuadrada(num1*num2*num3*.....*num20)

r=sum(lista)
Meda=r/cantidad #MedA = num1+num2+num3+.....+num20 / N

print("los numeros son",lista)
print("la medida geometrica es",MedG)
print("la medida aritmetica es",Meda)











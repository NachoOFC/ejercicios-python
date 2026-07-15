asignaturas=["mate","fisica","quimica","historia","lengua"]
notas=[]

for i in range(0,len(asignaturas)):
    print(asignaturas[i])
    nota=int(input("que nota sacaste :"))
    if nota>=5:
        notas.append(i)
    
for i in notas:
    asignaturas.remove(asignaturas[i])

print("tienes que repetir"+str(asignaturas))
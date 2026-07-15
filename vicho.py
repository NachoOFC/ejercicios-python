visitante = ['v','v','v','v','g','g','g']
rut = [10, 10, 10, 10, 3, 3, 3]
lista=[]
for a in range(0, len(rut)):
    x = rut.count(rut[a])
    if x >= 1:
        if rut[a] not in lista:
            lista.append(rut[a])
            print(visitante[a], "visito", x)
class persona:
    nombre="nacho"
    apellido="perez"
    sexo="masculino"
    rut="20.747.221-2"
    
    def hablar(self, mensaje):
        return mensaje
        
p = persona

print(persona.nombre)
print(persona.apellido)
print(persona.sexo)
print(persona.rut)

print(persona().hablar("holito,soy {0}".format(p.nombre)))

import random

# Genera un número aleatorio entre 1 y 10
numero_secreto = random.randint(1, 10)

# Pide al usuario que adivine el número
adivinanza = int(input("Adivina el número (entre 1 y 10): "))

# Verifica si el usuario acertó
if adivinanza == numero_secreto:
    print("¡Felicidades! Adivinaste el número.")
else:
    print(f"No, el número era {numero_secreto}. ¡Suerte para la próxima!")


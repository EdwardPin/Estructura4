import re
with open('Quijotet.txt', 'r' , encoding='latin-1') as file:
    texto =file.read()
    
años = re.findall(r'\b\d{4}\b', texto)

palabras_6 = re.findall(r'\b\w{6}\b', texto)

print(f"Se encontraron {len(años)} años.")
print("Algunos años encontrados:", años[:100])

print(f"Se encontraron {len(palabras_6)} palabras de 6 letras")
print("Algunas palabras de 6 letras:", palabras_6[:100])

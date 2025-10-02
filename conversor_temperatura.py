# Conversor de Temperatura

print("Conversor de Temperatura")
temp = float(input("Digite a temperatura: "))
origem = input("Unidade de origem (C/F/K): ").upper()
destino = input("Unidade de destino (C/F/K): ").upper()

resultado = None

# Converter para Celsius primeiro
if origem == "C":
    celsius = temp
elif origem == "F":
    celsius = (temp - 32) * 5/9
elif origem == "K":
    celsius = temp - 273.15
else:
    print("Unidade de origem inválida.")
    exit()

# Converter de Celsius para destino
if destino == "C":
    resultado = celsius
elif destino == "F":
    resultado = (celsius * 9/5) + 32
elif destino == "K":
    resultado = celsius + 273.15
else:
    print("Unidade de destino inválida.")
    exit()

print(f"{temp:.2f}{origem} = {resultado:.2f}{destino}")
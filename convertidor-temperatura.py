#Convertidor de Temperatura

unidades = {
    1: ("°C", "°F"),
    2: ("°C", "K"),
    3: ("°F", "°C"),
    4: ("°F", "K"),
    5: ("K", "°C"),
    6: ("K", "°F")
}

#Funciones

def conversiones(conversion, temperatura):
    origen, destino = unidades.get(conversion, (None, None))
    if conversion == 1:  # Celsius → Fahrenheit
        resultado =(temperatura * 9/5) + 32
    elif conversion == 2:  # Celsius → Kelvin
        resultado =temperatura + 273.15
    elif conversion == 3:  # Fahrenheit → Celsius
        resultado = (temperatura - 32) * 5/9
    elif conversion == 4:  # Fahrenheit → Kelvin
        resultado= (temperatura - 32) * 5/9 + 273.15
    elif conversion == 5:  # Kelvin → Celsius
        resultado = temperatura - 273.15
    elif conversion == 6:  # Kelvin → Fahrenheit
        resultado= (temperatura - 273.15) * 9/5 + 32
    else:
        return None
    return resultado, origen, destino

def verificar_numero(valor):
    try:
        if "." in str(valor):
            float(valor)
        else:
            int(valor)
        return True
    except ValueError:
        return False


def verificacion_manual(temperatura, conversion):
    while True:
        verificar = input("¿Desea modificar algún dato? (s/n): ").lower()
        if verificar == "n":
            break
        elif verificar == "s":
            opcion = input("¿Qué desea modificar? (temperatura/tipo): ").lower()
            if opcion == "temperatura":
                temperatura = input("Ingrese la nueva temperatura: ")
            elif opcion == "tipo":
                while True:
                    nuevo_tipo = input("Ingrese el nuevo tipo de conversión (1–6): ")
                    if verificar_numero(nuevo_tipo):
                        nuevo_tipo = int(nuevo_tipo)
                        if 1 <= nuevo_tipo <= 6:
                          conversion = nuevo_tipo
                          break
                        else:
                            print("Por favor, ingrese una opción entre 1 y 6.")
                else:
                    print("Por favor, ingrese un número válido.")
            else:
                print("Opción no válida.")
        else:
            print("Por favor, responda 's' o 'n'.")
    return temperatura, conversion



##Inicio del Programa#
print("Bienvenido al convertidor de temperatura de: Celsius, Fahrenheit y Kelvin" \
" \n A continuacion primero debe ingresar la temperatura y la conversion deseada" \
" \n Despues de escribir cada opcion debe oprimir enter para continuar" )


while True:
    temperatura = input("Ingrese la temperatura: ")
    if verificar_numero(temperatura):
        temperatura = float(temperatura)
        break
    else:
        print("Por favor, ingrese un número válido.")

for key, (origen, destino) in unidades.items():
    print(f"{key}) {origen} → {destino}")

while True:
    try:
        conversion = input("Seleccione la conversión (1–6): ")
        if verificar_numero(conversion):
            conversion = int(conversion)
            if 1 <= conversion <= 6:
                break
            else:
                print("Por favor, elija una opción entre 1 y 6.")
            break
        else:
            print("Por favor, ingrese un número válido.")

    except ValueError:
        print("Debe ingresar un número válido.")

print("Usted escogió la opción", conversion, "y la temperatura", temperatura)
temperatura, conversion = verificacion_manual(temperatura, conversion)

resultado = conversiones(conversion, temperatura)
if resultado is not None:
        resultado, origen, destino = conversiones(conversion, temperatura)
        print(f"\n{temperatura}{origen} equivalen a {resultado:.2f}{destino}")
else:
        print("Opción inválida")

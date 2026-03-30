
# Estudiante: [Johnny Javier Salazar Leon]
# ---------------------------------------------------------

#------------EJercercicios a desarrollar----------------

#  programa que aplica ciclos y condicionales para resolver:
# [1] Numero Divisible (Uso de módulo)
# [2] Clasificación de Edad (Estructura elif)
# [3] Año Bisiesto (Validación con isinstance)
# [4] Cambia Vocales (Uso de ciclo for)
# [5] Menú Calculadora (Uso de ciclo while)

#------------EJercercicios a desarrollar----------------

# n1 / n2: parámetros numéricos para verificar divisibilidad 
# edad: parámetro entero para clasificar etapa de vida 
# year: parámetro para validar si un año es bisiesto 
# texto: string de entrada para reemplazar vocales 
# opcion: captura la selección del menú del usuario 


# --- EJERCICIO 1: Numero Divisible ---
def es_divisible(n1, n2): #Compara si ese resultado es idéntico a cero
    # Proceso: Realiza el cálculo para generar la condición 
    if n1 % n2 == 0:
        return True
    else:
        return False

# --- EJERCICIO 2: Edad ---
def clasificar_edad(edad):
    # Clasificación según rangos establecidos 
    if 0 <= edad <= 3:
        return "Bebé"
    elif 4 <= edad <= 12:
        return "Niño(a)"
    elif 13 <= edad <= 17:
        return "Adolescente"
    elif 18 <= edad <= 30:
        return "Adulto joven"
    elif 31 <= edad <= 65:
        return "Adulto"
    elif edad > 65:
        return "Adulto mayor"

# --- EJERCICIO 3: Año Bisiesto ---
def es_bisiesto(year):
    # IMPORTANTE: Validar que sea número entero positivo usando isinstance 
    if isinstance(year, int) and year > 0:
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            return True
        else:
            return False
    else:
        return "Entrada no válida"

# --- EJERCICIO 4: Cambia Vocales ---
def cambia_vocales(texto):
    nuevo_texto = ""
    # Uso de ciclo for para recorrer el string 
    for letra in texto:
        if letra == "A" or letra == "a":
            nuevo_texto += "4"
        elif letra == "E" or letra == "e":
            nuevo_texto += "3"
        elif letra == "I" or letra == "i":
            nuevo_texto += "1"
        elif letra == "O" or letra == "o":
            nuevo_texto += "0"
        else:
            nuevo_texto += letra
    return nuevo_texto

# --- EJERCICIO 5: Menú Calculadora ---
def menu_calculadora():
    continuar = True
    # Uso de while para mantener el programa activo 
    while continuar:
        print("\n--- MENÚ CALCULADORA ---")
        print("[1] Suma\n[2] Resta\n[3] Multiplicación\n[4] Potencia\n[5] División\n[6] División Entera\n[0] Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "0":
            print("Adiós")
            continuar = False # Termina el while 
        
        elif opcion in ["1", "2", "3", "4", "5", "6"]:
            # Se solicitan y validan los números 
            a = float(input("Entrada → Numero a: "))
            b = float(input("Entrada → Numero b: "))
            
            if opcion == "1": print(f"Resultado: {a + b}")
            elif opcion == "2": print(f"Resultado: {a - b}")
            elif opcion == "3": print(f"Resultado: {a * b}")
            elif opcion == "4": print(f"Resultado: {a ** b}")
            elif opcion == "5": print(f"Resultado: {a / b}")
            elif opcion == "6": print(f"Resultado: {a // b}")
        else:
            print("Opción no válida.")

# Llamada al menú para probar el programa
menu_calculadora()


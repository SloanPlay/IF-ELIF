# ============================================
# 20 EJERCICIOS CON IF Y ELSE EN PYTHON
# ============================================


# 1. Número positivo, negativo o cero
def ejercicio1():
    num = float(input("Ingrese un número: "))
    if num > 0:
        print("El número es positivo.")
    elif num < 0:
        print("El número es negativo.")
    else:
        print("El número es cero.")

# 2. Número par o impar
def ejercicio2():
    num = int(input("Ingrese un número entero: "))
    if num % 2 == 0:
        print("El número es par.")
    else:
        print("El número es impar.")

# 3. Mayor de edad
def ejercicio3():
    edad = int(input("Ingrese su edad: "))
    if edad >= 18:
        print("Es mayor de edad.")
    else:
        print("Es menor de edad.")

# 4. Múltiplo de 5
def ejercicio4():
    num = int(input("Ingrese un número: "))
    if num % 5 == 0:
        print("Es múltiplo de 5.")
    else:
        print("No es múltiplo de 5.")

# 5. Descuento por edad
def ejercicio5():
    edad = int(input("Ingrese su edad: "))
    if edad >= 60:
        print("Aplica para el descuento del 50%.")
    else:
        print("No aplica para el descuento.")

# 6. Calificación aprobatoria
def ejercicio6():
    cal = float(input("Ingrese su calificación (0-100): "))
    if cal >= 60:
        print("Aprobado.")
    else:
        print("Reprobado.")

# 7. Día de la semana
def ejercicio7():
    dia = int(input("Ingrese un número del 1 al 7: "))
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    if 1 <= dia <= 7:
        print("El día es:", dias[dia - 1])
    else:
        print("Número inválido.")

# 8. Número mayor entre dos
def ejercicio8():
    a = float(input("Ingrese el primer número: "))
    b = float(input("Ingrese el segundo número: "))
    if a > b:
        print(f"{a} es mayor que {b}")
    elif b > a:
        print(f"{b} es mayor que {a}")
    else:
        print("Son iguales.")

# 9. Mayor entre tres números
def ejercicio9():
    a = float(input("Ingrese el primer número: "))
    b = float(input("Ingrese el segundo número: "))
    c = float(input("Ingrese el tercer número: "))
    mayor = max(a, b, c)
    print(f"El número mayor es {mayor}")

# 10. Clasificación de ángulos
def ejercicio10():
    angulo = float(input("Ingrese el valor del ángulo en grados: "))
    if angulo < 90:
        print("Ángulo agudo.")
    elif angulo == 90:
        print("Ángulo recto.")
    elif angulo < 180:
        print("Ángulo obtuso.")
    elif angulo == 180:
        print("Ángulo llano.")
    else:
        print("Ángulo inválido.")

# 11. Cálculo de impuestos
def ejercicio11():
    salario = float(input("Ingrese su salario mensual: "))
    if salario < 10000:
        impuesto = 0
    elif salario <= 30000:
        impuesto = salario * 0.10
    else:
        impuesto = salario * 0.20
    print(f"Impuesto a pagar: ${impuesto:.2f}")

# 12. Clasificación de números
def ejercicio12():
    nums = [float(input(f"Ingrese el número {i+1}: ")) for i in range(3)]
    positivos = sum(n > 0 for n in nums)
    negativos = sum(n < 0 for n in nums)
    ceros = sum(n == 0 for n in nums)
    if positivos == 3:
        print("Todos son positivos.")
    elif negativos == 3:
        print("Todos son negativos.")
    elif ceros > 0:
        print("Hay ceros.")
    else:
        print("Hay mezcla de signos.")

# 13. Verificación de año bisiesto
def ejercicio13():
    año = int(input("Ingrese un año: "))
    if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
        print("Es un año bisiesto.")
    else:
        print("No es bisiesto.")

# 14. Conversión de calificaciones
def ejercicio14():
    cal = float(input("Ingrese la calificación (0-100): "))
    if cal >= 90:
        print("A")
    elif cal >= 80:
        print("B")
    elif cal >= 70:
        print("C")
    elif cal >= 60:
        print("D")
    else:
        print("F")

# 15. Comparación de tres longitudes (triángulo posible)
def ejercicio15():
    a = float(input("Ingrese la longitud 1: "))
    b = float(input("Ingrese la longitud 2: "))
    c = float(input("Ingrese la longitud 3: "))
    if a + b > c and a + c > b and b + c > a:
        print("Pueden formar un triángulo.")
    else:
        print("No pueden formar un triángulo.")

# 16. Calculadora de descuentos
def ejercicio16():
    precio = float(input("Ingrese el precio del producto: "))
    if precio < 50:
        descuento = 0
    elif precio <= 100:
        descuento = precio * 0.05
    else:
        descuento = precio * 0.10
    print(f"Descuento aplicado: ${descuento:.2f}")
    print(f"Total a pagar: ${precio - descuento:.2f}")

# 17. Tipo de triángulo
def ejercicio17():
    a = float(input("Ingrese la longitud 1: "))
    b = float(input("Ingrese la longitud 2: "))
    c = float(input("Ingrese la longitud 3: "))
    if a == b == c:
        print("Triángulo equilátero.")
    elif a == b or a == c or b == c:
        print("Triángulo isósceles.")
    else:
        print("Triángulo escaleno.")

# 18. Evaluación de temperatura
def ejercicio18():
    temp = float(input("Ingrese la temperatura en °C: "))
    if temp < 0:
        print("Hace mucho frío.")
    elif temp <= 20:
        print("Clima fresco.")
    elif temp <= 30:
        print("Clima agradable.")
    else:
        print("Hace mucho calor.")

# 19. Conversión de horas a turnos
def ejercicio19():
    hora = int(input("Ingrese la hora (0-23): "))
    if 6 <= hora <= 11:
        print("Mañana")
    elif 12 <= hora <= 17:
        print("Tarde")
    elif 18 <= hora <= 23:
        print("Noche")
    elif 0 <= hora <= 5:
        print("Madrugada")
    else:
        print("Hora inválida.")

# 20. Clasificación de IMC
def ejercicio20():
    peso = float(input("Ingrese su peso en kg: "))
    altura = float(input("Ingrese su altura en metros: "))
    imc = peso / (altura ** 2)
    print(f"Su IMC es: {imc:.2f}")
    if imc < 18.5:
        print("Bajo peso.")
    elif imc < 25:
        print("Normal.")
    elif imc < 30:
        print("Sobrepeso.")
    else:
        print("Obesidad.")

# ============================================
# MENÚ PRINCIPAL
# ============================================
def menu():
    while True:
        print("\n=== MENÚ DE EJERCICIOS IF/ELSE ===")
        for i in range(1, 21):
            print(f"{i}. Ejercicio {i}")
        print("0. Salir")

        opcion = input("Seleccione un ejercicio: ")
        if opcion == "0":
            print("¡Hasta luego!")
            break
        elif opcion.isdigit() and 1 <= int(opcion) <= 20:
            globals()[f"ejercicio{opcion}"]()
        else:
            print("Opción inválida.")

# Ejecutar el menú
if __name__ == "__main__":
    menu()

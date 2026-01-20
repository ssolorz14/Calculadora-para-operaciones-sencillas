print("Bienvenido a la calculadora v1.0 programada por Santiago Solórzano como proyecto personal y práctica de aprendizaje")
while True:
    try:
        num1 = float(input("Ingresa el primer número"))
        num2 = float(input("Ingresa el segundo número"))
    except:
        print("Error: No hay números válidos")
        continue
    operacion = input("Elige la operacón a realizar (+ , - , * , /)")
    if operacion == "+":
        resultado = num1 + num2
    elif operacion == "-":
        resultado = num1 - num2
    elif operacion == "*":
        resultado = num1 * num2
    elif operacion == "/":
        if num2 == 0:
            print("Error, no se puede dividir entre 0")
            continue
        resultado = num1 / num2
    else:
        print("Operación no válida")
        continue
    print("Resultado:", resultado)
    continuar = input("Quieres volver a usar la calculadora? (si / no)").lower()
    if continuar != "si":
        print("Gracias por usar la calculadora, fue un placer atenderte")
        break
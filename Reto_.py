def dividir_numeros():
    try:
        # Solicitar al usuario que introduzca dos números
        numero1 = int(input("Ingresa un numero: "))
        numero2 = int(input("Ingresa otro numero: "))

        # Realizar la división y guardar el resultado
        resultado = numero1 / numero2
        print(resultado)

        # Devolver el resultado de la división
        return resultado

    except ValueError:
        print("Error: Debes ingresar números enteros válidos")
        return None

    except ZeroDivisionError:
        print("Error: No se puede dividir entre cero")
        return None

    finally:                         
        print("Validación exitosa")   
        
# Llamada a la función
dividir_numeros()
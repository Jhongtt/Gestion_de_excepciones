# Gestion_de_excepciones

# Excepciones en Python

## Try-except

En Python, los errores durante la ejecución de un programa se denominan excepciones. Cuando ocurre un error, el programa normalmente se detiene y muestra un mensaje de error. Sin embargo, en muchas situaciones, queremos que nuestro programa continúe funcionando incluso cuando se produce un error. Aquí es donde entra en juego el manejo de excepciones mediante la estructura try-except.

Podemos pensar en el manejo de excepciones como un plan B para nuestro código. Es como decir: intenta hacer esto, pero si algo sale mal, haz esto otro en su lugar.

```python
try:
    numero1 = 10
    numero2 = 0
    resultado = numero1 / numero2
    print(f"El resultado es: {resultado}")
except:
    print("No se puede dividir entre cero.")
```

Es una buena práctica capturar tipos específicos de excepciones en lugar de usar un bloque except genérico. Esto nos permite manejar diferentes tipos de errores de manera diferente.

```python
try:
    numero = int(input("Introduce un número: "))
    resultado = 100 / numero
    print(f"100 dividido por {numero} es {resultado}")
except ZeroDivisionError:
    print("No puedes dividir entre cero.")
except ValueError:
    print("Debes introducir un número válido.")
```

A veces queremos acceder a la información detallada sobre la excepción que ocurrió. Podemos hacerlo asignando la excepción a una variable.

```python
try:
    with open("archivo_inexistente.txt", "r") as archivo:
        contenido = archivo.read()
except FileNotFoundError as error:
    print(f"Error: {error}")
    print("Creando un archivo nuevo...")
    with open("archivo_inexistente.txt", "w") as archivo:
        archivo.write("Este es un archivo nuevo")
```

Si queremos manejar varias excepciones de la misma manera, podemos agruparlas en una tupla.

```python
try:
    archivo = open("datos.txt", "r")
    valor = int(archivo.readline().strip())
    resultado = 100 / valor
except (FileNotFoundError, ValueError, ZeroDivisionError) as e:
    print(f"Ocurrió un error: {type(e).__name__}")
    print(f"Descripción: {e}")
```

El manejo de excepciones es especialmente útil cuando trabajamos con entrada de usuario, operaciones de archivos o conexiones de red, donde los errores son comunes.

```python
def obtener_edad():
    while True:
        try:
            edad = int(input("¿Cuál es tu edad? "))
            if edad < 0:
                print("La edad no puede ser negativa.")
                continue
            return edad
        except ValueError:
            print("Por favor, introduce un número entero.")

edad_usuario = obtener_edad()
print(f"Tu edad es: {edad_usuario}")
```


## Tipos comunes de excepciones

Python incluye una variedad de excepciones predefinidas que cubren los errores más frecuentes que podemos encontrar durante la ejecución de nuestros programas.

ZeroDivisionError se produce cuando intentamos dividir un número entre cero.

```python
try:
    resultado = 5 / 0
except ZeroDivisionError:
    print("No es posible dividir entre cero")
```

OverflowError ocurre cuando una operación aritmética produce un número demasiado grande para ser representado.

```python
try:
    resultado = 10.0 ** 1000000
except OverflowError:
    print("El número es demasiado grande para ser representado")
```

TypeError se produce cuando una operación o función se aplica a un objeto de tipo inapropiado.

```python
try:
    resultado = "42" + 10
except TypeError:
    print("No se pueden sumar tipos diferentes")
```

ValueError ocurre cuando una función recibe un argumento del tipo correcto pero con un valor inapropiado.

```python
try:
    numero = int("abc")
except ValueError:
    print("La cadena no representa un número válido")
```

IndexError se produce al intentar acceder a un índice que está fuera del rango de una secuencia.

```python
try:
    lista = [1, 2, 3]
    elemento = lista[10]
except IndexError:
    print("El índice está fuera del rango de la lista")
```

KeyError ocurre cuando intentamos acceder a una clave que no existe en un diccionario.

```python
try:
    diccionario = {"nombre": "Ana", "edad": 25}
    valor = diccionario["telefono"]
except KeyError:
    print("La clave 'telefono' no existe en el diccionario")
```

FileNotFoundError se produce cuando intentamos abrir un archivo que no existe.

```python
try:
    with open("archivo_inexistente.txt", "r") as archivo:
        contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe")
```

AttributeError se produce al intentar acceder a un atributo o método que no existe.

```python
try:
    texto = "Hola"
    longitud = texto.size
except AttributeError:
    print("El objeto string no tiene el atributo 'size'")
```

NameError ocurre cuando intentamos usar una variable o nombre que no está definido.

```python
try:
    print(variable_no_definida)
except NameError:
    print("La variable no está definida")
```

Cuando no estamos seguros de qué excepción podría ocurrir, podemos usar este patrón para identificarla.

```python
try:
    resultado = eval(input("Introduce una expresión: "))
except Exception as e:
    print(f"Error de tipo: {type(e).__name__}")
    print(f"Descripción: {e}")
```


## Else y finally

Además de los bloques try y except, disponemos de dos cláusulas adicionales que nos permiten controlar con mayor precisión el flujo de ejecución: else y finally.

La cláusula else se ejecuta únicamente cuando no ocurre ninguna excepción en el bloque try. Podemos pensar en ella como el código que se ejecuta cuando todo sale bien.

```python
try:
    numero = int(input("Introduce un número: "))
    resultado = 100 / numero
except ValueError:
    print("Debes introducir un número válido.")
except ZeroDivisionError:
    print("No puedes dividir entre cero.")
else:
    print(f"El resultado es: {resultado}")
```

La cláusula else resulta especialmente útil para separar el código que podría fallar del código que depende de su éxito.

```python
try:
    archivo = open("datos.txt", "r")
    contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe.")
    contenido = ""
else:
    print("Archivo leído correctamente.")
    archivo.close()
```

La cláusula finally contiene código que se ejecuta siempre, independientemente de si ocurrió una excepción o no. Es ideal para tareas de limpieza como cerrar archivos o conexiones.

```python
try:
    archivo = open("registro.txt", "w")
    archivo.write("Operación iniciada\n")
    resultado = 10 / int(input("Introduce un número: "))
    archivo.write(f"Resultado: {resultado}\n")
except ZeroDivisionError:
    archivo.write("Error: División por cero\n")
except ValueError:
    archivo.write("Error: Valor no válido\n")
finally:
    archivo.write("Operación finalizada\n")
    archivo.close()
    print("Proceso completado")
```

Podemos usar ambas cláusulas en el mismo bloque try-except para obtener un control aún más preciso.

```python
try:
    archivo = open("datos.txt", "r")
    contenido = archivo.read()
except FileNotFoundError:
    print("El archivo no existe, se creará uno nuevo.")
    archivo = open("datos.txt", "w")
    archivo.write("Archivo creado automáticamente")
else:
    print(f"Contenido leído: {contenido}")
finally:
    print("Operación de archivo completada.")
    archivo.close()
```

El orden de ejecución de estas cláusulas es el siguiente: primero se ejecuta el bloque try, luego el bloque except si ocurrió una excepción, luego el bloque else si no ocurrió ninguna excepción, y finalmente el bloque finally siempre se ejecuta al final.

```python
def demostrar_orden():
    try:
        print("1. Ejecutando bloque try")
    except ZeroDivisionError:
        print("2. Ejecutando bloque except")
    else:
        print("3. Ejecutando bloque else")
    finally:
        print("4. Ejecutando bloque finally")

    print("5. Continuando después del bloque try")

demostrar_orden()
```

Si hay una sentencia return en cualquiera de estos bloques, el bloque finally se ejecutará antes de que el valor sea devuelto.

```python
def dividir(a, b):
    try:
        resultado = a / b
        return resultado
    except ZeroDivisionError:
        print("Error: División por cero")
        return None
    finally:
        print("División finalizada")

print(dividir(10, 2))
print(dividir(10, 0))
```


## Lanzar excepciones

Python también nos permite lanzar nuestras propias excepciones de forma deliberada. Esta capacidad es fundamental cuando desarrollamos funciones o bibliotecas que necesitan comunicar condiciones de error a quien las utiliza.

La forma más básica de lanzar una excepción es mediante la instrucción raise, seguida del tipo de excepción que queremos generar.

```python
def dividir(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero")
    return a / b

try:
    resultado = dividir(10, 0)
except ZeroDivisionError as e:
    print(f"Error: {e}")
```

Las excepciones deben lanzarse cuando una función recibe argumentos inválidos.

```python
def calcular_raiz_cuadrada(numero):
    if numero < 0:
        raise ValueError("No se puede calcular la raíz cuadrada de un número negativo")
    return numero ** 0.5
```

También se deben lanzar cuando no se cumplen las condiciones necesarias para ejecutar una operación.

```python
def retirar_dinero(cuenta, cantidad):
    if not cuenta.esta_activa:
        raise ValueError("La cuenta no está activa")
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser positiva")
    if cantidad > cuenta.saldo:
        raise ValueError("Saldo insuficiente")
    cuenta.saldo -= cantidad
    return cuenta.saldo
```

A veces queremos capturar una excepción, realizar alguna acción como registrar el error, y luego volver a lanzarla para que sea manejada en un nivel superior.

```python
def procesar_archivo(ruta):
    try:
        with open(ruta, 'r') as archivo:
            return archivo.read()
    except FileNotFoundError as e:
        print(f"Registrando error: {e}")
        raise
```

Para aplicaciones más complejas, es útil definir nuestros propios tipos de excepciones creando clases que hereden de Exception.

```python
class SaldoInsuficienteError(Exception):
    def __init__(self, saldo, cantidad):
        self.saldo = saldo
        self.cantidad = cantidad
        self.deficit = cantidad - saldo
        mensaje = f"No hay suficiente saldo. Saldo: {saldo}, Cantidad solicitada: {cantidad}"
        super().__init__(mensaje)

def retirar(cuenta, cantidad):
    if cantidad > cuenta.saldo:
        raise SaldoInsuficienteError(cuenta.saldo, cantidad)
    cuenta.saldo -= cantidad
    return cuenta.saldo
```

Al lanzar excepciones es importante incluir mensajes claros con información específica sobre qué salió mal.

```python
def procesar_datos(datos):
    if datos is None:
        raise ValueError("Los datos no pueden ser None")
    if not isinstance(datos, list):
        raise TypeError("Los datos deben ser una lista")
    if len(datos) == 0:
        raise ValueError("La lista de datos no puede estar vacía")
```

El siguiente es un ejemplo completo de cómo usar excepciones para validar la entrada del usuario.

```python
def obtener_edad():
    while True:
        try:
            entrada = input("Introduce tu edad: ")
            if not entrada.strip():
                raise ValueError("La entrada no puede estar vacía")
            edad = int(entrada)
            if edad < 0:
                raise ValueError("La edad no puede ser negativa")
            if edad > 120:
                raise ValueError("La edad parece demasiado alta")
            return edad
        except ValueError as e:
            if str(e).startswith("invalid literal for int"):
                print("Por favor, introduce un número válido")
            else:
                print(f"Error: {e}")

try:
    edad_usuario = obtener_edad()
    print(f"Tu edad es: {edad_usuario}")
except KeyboardInterrupt:
    print("\nOperación cancelada por el usuario")
```
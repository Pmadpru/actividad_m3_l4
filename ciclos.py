# 1 Escribe un programa que imprima los números del 1 al 5 usando un ciclo while.

numero_while= 1 #declaro variable para usar con el while

while numero_while < 6: 

    print(numero_while)

    numero_while = numero_while + 1

# 2 Escribe un ciclo for que recorra una lista de frutas (["manzana", "plátano", "naranja"]) y las imprima  en pantalla.

frutas = ['manzana','plátano','naranja']

for fruta in frutas:
    print(fruta)

# 3 Crea un ciclo for que recorra los números del 1 al 10. Si encuentra un número par, imprime "Par", si es impar, imprime "Impar".

for numero in range(1,11):

    if numero%2 == 0:
        print(f'{numero} es par')
    else:
        print(f'{numero} es impar')

# 4 Escribe un ciclo while True que solicite ingresar un número. El ciclo debe terminar si el número ingresado es  0. Usa break para salir.

while True:

    numero_ingresado = int(input('ingrese un numero: '))

    if numero_ingresado == 0 :
        break
    else:
        print('ingrese 0 para detener el bucle')

# 5 Escribe un programa que imprima una tabla de multiplicar del 1 al 3, usando un ciclo for dentro de otro for.

for numero1 in range(1,4):

    for numero2 in range(1,11):
        print(numero1*numero2)

# 6 Recorre una lista de nombres. Si el nombre es "Juan", omítelo usando continue. Imprime todos los demás.

nombres = ['Manuel','Javiera','Andrés','Paula','Juan','Marcela','Pablo','Hilda']

for nombre in nombres:

    if nombre == 'Juan':
        continue
    else:
        print(nombre)
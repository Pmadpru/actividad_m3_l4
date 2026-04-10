# 1 Escribe un programa que imprima los números del 1 al 5 usando un ciclo while.
print('\nEjercio 1')
numero_while= 1 #declaro variable para usar con el while

while numero_while < 6: 

    print(numero_while) #imprime número

    numero_while = numero_while + 1 #agrega uno al contador para que se llegue a cumplir la condicion para que termine el while

# 2 Escribe un ciclo for que recorra una lista de frutas (["manzana", "plátano", "naranja"]) y las imprima  en pantalla.
print('\nEjercio 2')
frutas = ['manzana','plátano','naranja'] # declaro lista solicitada

for fruta in frutas: # recorro lista e imprimo elemento
    print(fruta)

# 3 Crea un ciclo for que recorra los números del 1 al 10. Si encuentra un número par, imprime "Par", si es impar, imprime "Impar".
print('\nEjercio 3')
for numero in range(1,11): #recorro rango del 1 al 10

    if numero%2 == 0: # por cada numero saco el mod 2 y si resulta 0 entonces es par si no es impar
        print(f'{numero} es par')
    else:
        print(f'{numero} es impar')

# 4 Escribe un ciclo while True que solicite ingresar un número. El ciclo debe terminar si el número ingresado es  0. Usa break para salir.
print('\nEjercio 4')
while True:

    numero_ingresado = int(input('ingrese un numero: ')) # se pide ingresar un numero 

    if numero_ingresado == 0 : # si el numero es 0 entonces se detiene el bucle por medio del break de lo contrario muestra un mensaje.
        break
    else:
        print('ingrese 0 para detener el bucle')

# 5 Escribe un programa que imprima una tabla de multiplicar del 1 al 3, usando un ciclo for dentro de otro for.
print('\nEjercio 5')
for numero1 in range(1,4): # primero recorro un rango del 1 al 3 

    for numero2 in range(1,11): # anido este for con un rango del 1 al 10 para imprimir la lista.
        print(numero1*numero2)

# 6 Recorre una lista de nombres. Si el nombre es "Juan", omítelo usando continue. Imprime todos los demás.
print('\nEjercio 6')
nombres = ['Manuel','Javiera','Andrés','Paula','Juan','Marcela','Pablo','Hilda'] # declaro una lista con nombres icluyendo 'Juan'
print(f'Lista original: {nombres}')
for nombre in nombres: #recorro lista de nombres usando un for

    if nombre == 'Juan': # si el nombre es Juan entonces no imprime nada y continua con el sgte ciclo.
        continue
    else:
        print(nombre) # si no es Juan entonces se imprime el nombre.
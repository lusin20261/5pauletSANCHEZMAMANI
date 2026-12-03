print("===========================================")
print("       🔥😛BIENVENIDO A MI CALCULADORA😛🔥 ")
print("===========================================")

while True:
    print("")
    print("¿Que operacion deseas realizar?")
    print("1.Multiplcar")
    print("2.Dividir")
    print("3.Sumar")
    print("4.Restar")
    print("5.Salir")
    print("-----------------------------")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        num1 = input ("Ingresa  el primer numero")
        num1 = int (num1)
        num2 = input ("ingresa el segundo numero")
        num2 = int (num2)
        print ("El resultado de la multiplicacion es:" , num1 * num2)

    elif opcion == "2":
        num1 = input ("Ingresa el primer numero")
        num1 = int (num1)
        num2 = input ("Ingresa el segundo numero")
        num2 = int (num2)   
        print ("El resultado de la division es:" , num1 / num2)
    elif opcion == "3":
        num1 = input ("ingresa el primer numero")
        num1 = int (num1)
        num2 = input ("Ingresa el segundo numero")
        num2 = int (num2)
        print ("El resultado de la suma es:" , num1 + num2 )
    elif opcion == "4":
        num1 = input ("Ingresa el primer numero")
        num1 = int (num1)
        num2 = input ("Ingresa el segundo numero")
        num2 = int (num2)
        print ("El resultado de la resta:" , num1 - num2)      
    elif opcion == "5":
        print ("!Gracias por usar la calculadora¡")
        break    
    else:
        print("Opcion incorrecta. intenta nuevamente.")

    #Aqui podemos agregar mas operaciones , como suma y resta.
print("===============================")
print("       ¡Hasta pronto")
print("===============================")
       






























































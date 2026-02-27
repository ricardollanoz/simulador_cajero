#SIMULADOR  CAJERO AUTOMATICO

#Programa sencillo que simule operaciones basicas de un cajero

#                          INICIO 

saldo_inicial = int(1000)
print("BIENVENIDO")
numero_operaciones = int(input("cuantas operaciones desea realizar?: "))

#                           MENÚ

print("1. Consultar saldo")
print("2. Retirar dinero")
print("3. Depositar dinero")
opcion = int(input("Elegir una opcion: "))

#OPCION 1 SALDO A CONSULTAR

if opcion == 1:
    print("Su saldo actual: ", saldo_inicial)

#OPCION 2 RETIRO DE DINERO

if opcion == 2:
    monto_retiro = int(input("Ingrese el monto a retirar: "))
    if monto_retiro > saldo_inicial:
        print("fondos insuficientes")
    if monto_retiro > 0 <= saldo_inicial:
        print("Su retiro ha sido exitos, nuevo saldo:", saldo_inicial - monto_retiro)
        print("Excente dia, adiós")
    
    else:
        
        while monto_retiro:
            if monto_retiro < 0:
                print("saldo ingresado erroneo, Ingrese correctamente el monto ")
                monto_retiro = int(input("Ingrese el monto a retirar: "))
            else:
                monto_retiro <= saldo_inicial
                print("Su retiro ha sido exitos, nuevo saldo:", saldo_inicial - monto_retiro)
                print("Excente dia, adiós")
                monto_retiro = False

            
#OPCION 3 DEPOSITO DE DINERO

if opcion == 3:
    monto_depositar = int(input("Ingrese el monto a depositar: "))
    while monto_depositar:
        if monto_depositar < 0:
            print("saldo ingresado erroneo, Ingrese correctamente el monto ")
            monto_depositar = int(input("Ingrese el monto a depositar: "))
        else:
            print("nuevo saldo", monto_depositar + saldo_inicial)
            monto_depositar= False

            

        
        

        







# EJERCICIO: Utilizando Programación Orientada a Objetos Declara una Programa de Cuentas Bancarias para Transferir entre Cuentas.
import random

class CuentaBancaria():
    def __init__(self, id, saldo, nombre_titular, nro_cuenta, usuario, clave, maximo_retiro):
        self.id = id
        self.saldo = saldo
        self.nombre_titular = nombre_titular
        self.nro_cuenta = nro_cuenta
        self.usuario = usuario
        self.clave = clave
        self.maximo_retiro = maximo_retiro
    
    def retirar(self, monto_retirar):
        if(monto_retirar > self.maximo_retiro):
            return "Error: Excede máximo retiro de la cuenta"
        elif(monto_retirar > self.saldo):
            return "Error: Saldo Insuficiente"
        else:
            self.saldo -= monto_retirar
            return "Retiro Exitoso"
    
    def depositar(self, monto_depositar):
        self.saldo += monto_depositar
        return "Deposito Exitoso"

    def consultar(self):
        return self.saldo
    
    def consultar_nro_cuenta(self):
        return self.nro_cuenta
    
    def transferir(self, monto_transferir, cuenta_receptora):
        retiro =self.retirar(monto_transferir) == "Retiro Exitoso"
        if(retiro):
            if(cuenta_receptora.depositar(monto_transferir) == "Deposito Exitoso"):
                return "Transferencia Exitosa"
        else:
            return retiro

cuentas = []

def registrar():
    nombre = input("Ingresa tu nombre: ")
    saldo_inicial = float(input("Ingresa monto de deposito inicial: "))
    usuario = input("Ingresa tu usuario: ")
    clave = input("Ingresa tu clave: ") 
    nro_cuenta = random.randint(10000000, 99999999)
    cuenta = CuentaBancaria(len(cuentas), saldo_inicial, nombre, nro_cuenta, usuario, clave, 2000)
    cuentas.append(cuenta)
    print("Cuenta creada exitosamente")
    print(f"Su numero de cuenta es {nro_cuenta}\n")

def iniciar(cuenta):
    
    while (True):
        opcion = int(input('''Ingresa una opcion: 
[1] Depositar
[2] Retirar
[3] Consultar
[4] Transferir
[5] Consultar Numero de Cuenta
[6] Salir
'''))
        
        if opcion == 1:
            monto_deposito = float(input("Ingresa el monto a depositar: "))
            deposito = cuenta.depositar(monto_deposito)
            print(deposito)
            print(f"Su saldo actual es: {cuenta.consultar()}\n")

        elif opcion == 2:
            monto_retiro = float(input("Ingresa el monto a retirar: "))
            retiro = cuenta.retirar(monto_retiro)
            print(retiro)
            print(f"Su saldo actual es: {cuenta.consultar()}\n")

        elif opcion == 3:
            print(f"Su saldo actual es: {cuenta.consultar()}\n")

        elif opcion == 4:
            monto_transferir = float(input("Ingresa el monto a transferir: "))
            nro_cuenta_transferir = int(input("Ingresa el numero de cuenta a transferir: "))
            for item_cuenta in cuentas:
                if(int(item_cuenta.nro_cuenta) == int(nro_cuenta_transferir)):
                    transferencia = cuenta.transferir(monto_transferir, item_cuenta)
                    print(transferencia)
                    break
            else:
                print("Numero de cuenta no encontrado\n")

        elif opcion == 5:
            consulta_nro_cuenta = cuenta.consultar_nro_cuenta()
            print(f"Tu numero de cuenta es: {consulta_nro_cuenta}\n")

        elif opcion == 6:
            break

def loggear(): 
    usuario = input("Ingresa tu usuario: ")
    clave = input("Ingresa tu clave: ") 
    for cuenta in cuentas:
        if(cuenta.usuario == usuario):
            if(cuenta.clave == clave):
                print("Sesión Iniciada\n")
                iniciar(cuenta)
                break
            else:
                print("Clave Incorrecta\n")
                break
    else:
        print("Usuario no Encontrado\n")


print("\nBIENVENIDO A PYBANCO\n")

while (True):
    opcion = int(input('''Ingresa una opcion: 
[1] Iniciar Sesión
[2] Registrarme
[3] Salir
'''))
    
    if opcion == 1:
        loggear()
    elif opcion == 2:
        registrar()
    elif opcion == 3:
        break

print("Finalizado\n")
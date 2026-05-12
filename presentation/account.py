from business.AccountHelper import AccountHelper
import tabulate
class Account:

    def __init__(self):
        self.accountHelper = AccountHelper()

    def abrirCuenta(self, username):
        try:
            moneda = input("Ingrese el codigo de moneda (3 letras, ej: ARS):")
            self.accountHelper.crearCuenta(username, moneda)
            print("Cuenta en {} abierta con exito!".format(moneda.upper()))
        except Exception as e:
            print("Ocurrio un Error:{}".format(e.args[0]))
    
    def listaCuentas(self, username):
        try:
            accounts = self.accountHelper.getCuentas(username)
            if not accounts:
                print("No se encontraron cuentas registradas")
                return

            tabulate_data = [[moneda, saldo] for moneda, saldo in accounts.items()]
            print(tabulate.tabulate(tabulate_data, headers=["moneda", "saldo"], tablefmt="grid"))

        except Exception as e:
            print("Error: {}".format(e.args[0]))

        def ingresarSaldo(self, username):
            accounts = self.accountHelper.getCuentas(username)

            for account in accounts:
                if account == "ARS":
                    print("Cuenta de pesos Argentinos")
                else:
                    print("Debes abrir una cuenta en pesos Argentinos")
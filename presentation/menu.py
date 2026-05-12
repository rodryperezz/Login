from presentation.login import Login
from presentation.account import Account 


class Menu: 
    
    def __init__(self):
        self.login = Login()
        self.account = Account()

    def menu(self):
        print("Bienvenido a la Aplicacion")
        print("Ingrese una Opcion")
        print("1 - Iniciar Sesion")
        print("2 - Crear Usuario")
        print("0 - Salir")
        op = input().lstrip().rstrip()
        match op:
            case '1':
                user = self.login.iniciarSesion()
                if user is not None:
                    self.menuUsuario(user)
            case '2':
                self.registrarUsuario()
                return True
            case '0':
                return False
            case _:
                print("Opcion Incorrecta")
                return True

    def menuUsuario(self, user):
        print("Bienvenido al menu de usuario")
        print("Ingrese una Opcion")
        print("1 - Abrir cuenta")
        print("2 - Listar cuentas")
        print("3 - Ingresar Pesos Argentinos")
        print("0 - Salir")
        op = input().lstrip().rstrip()
        match op:
            case '1':
                self.account.abrirCuenta(user.getUsername())
            case '2':
                self.account.listaCuentas(user.getUsername())
            case '3':
                self.account.ingresarSaldo((user.getUsername))
            case '0':
                return print("Saliendo del programa...")
            case _:
                return print("Opcion invalida")
from data.dataHelper import DataHelper
import pycountry
from decimal import Decimal

class AccountHelper:
    def __init__(self):
        self.dataHelper = DataHelper()
        self.validCurrencies = [currency.alpha_3 for currency in pycountry.currencies]

    def checkCurrency(self, currency):
        currency = currency.upper().strip()
        if len(currency) != 3:
            raise ValueError("La moneda debe tener exactamente 3 caracteres")
        if currency not in self.validCurrencies:
            raise ValueError("Moneda invalida")
        return currency

    def chekDecimal(self,currency):
        try:
            amount = Decimal(amount)
            if amount < 0:
                raise ValueError("El monto no puede ser menor a 0")
            return amount
        except:
            raise ValueError("Monto invalido, por favor ingrese un numero decimal")

    def crearCuenta(self, username, moneda):
        moneda = self.checkCurrency(moneda)
        accounts = self.dataHelper.loadUserAccounts(username)
        if moneda in accounts:
            raise ValueError(f"Ya existe una cuenta con {moneda}")
        accounts[moneda] = str(Decimal('0'))
        self.dataHelper.saveUserAccount(username, accounts)

    def getCuentas(self, username):
        return self.dataHelper.loadUserAccounts(username)
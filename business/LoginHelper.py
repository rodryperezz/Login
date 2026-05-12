import re
import bcrypt
from data.dataHelper import DataHelper

class LoginHelper:

    def __init__(self):
        self.dataHelper = DataHelper()

    def sanitize(self,text):
        if not isinstance(text, str):
            raise TypeError("El texto debe ser una cadena")

        sanitizedText = text.strip().lower()
        sanitizedText = re.sub(r"\s+", "", sanitizedText)
        sanitizedText = re.sub(r"[^a-z0-9_-]", "", sanitizedText)

        if not sanitizedText:
            raise ValueError("El nombre de usuario no puede estar compuesto por caracteres ivalidos.")
        
        return sanitizedText

    def checkEqPwd(self,pwd1,pwd2):
        if pwd1 == pwd2:
            return 
        else:
            raise ValueError("Los passwords no coinciden")
    
    def prepareAndStorePwd(self,username,pwd):
        codedPwd = pwd.encode('utf-8')
        hashedPwd = bcrypt.hashpw(codedPwd,bcrypt.gensalt())
        self.dataHelper.addUser(username, hashedPwd.decode('utf-8'))

    def checkUserAndPwd(self,username,pwd):
        hashedpwd = self.dataHelper.getUser(username)
        if hashedpwd is None:
            raise ValueError("Usuario inexistente")
        if bcrypt.checkpw(pwd.encode('utf-8'),hashedpwd.encode('utf-8')) == False:
            raise ValueError("Password Incorrecto")
            

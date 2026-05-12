import json

class DataHelper:
    def __init__(self):
        self.usersFile = 'users.json'

    def addUser(self,username,hashedPwd):
        users = self.deserialize(self.usersFile)
        users[username] = hashedPwd
        self.serialize(users,self.usersFile)
    
    def getUser(self,username):
        users = self.deserialize(self.usersFile)
        try:
            return users[username] # OJO, si no existe, tira KeyError
        except KeyError:
            return None

    def serialize(self,data,file):
        with open(file,"w") as f:
            f.write(json.dumps(data,indent=4))

    def deserialize(self,file):
        with open(file,"r") as f:
            return json.loads(f.read())

    def loadUserAccounts(self, username):
        path = f'./data/userAcc{username}.json'
        try:
            return self.deserialize(path)
        except FileNotFoundError:
            return {}

    def saveUserAccount(self, username, data):
        path = f'./data/userAcc{username}.json'
        self.serialize(data, path)
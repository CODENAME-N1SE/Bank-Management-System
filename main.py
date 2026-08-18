import json
import random
import string
from pathlib import Path


class Bank:

    database = 'data.jason'
    data = []

    try:
        if Path(database).exists:
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("no database exists")
    except Exception as err:
        print(f" an exception occurred as { err }")


    @staticmethod
    def update():
        with open(Bank.database,'w') as fs:
            fs.write(json.dumps(Bank.data))




    def Createaccount(self):
        info = {
            "Name" : input("Enter your name -: "),
            "Age" : int(input("Enter your age -: ")),
            "Email" : input("Enter your email -: "),
            "Pin" : int(input("Enter your pin -: ")),
            "Account No." : 1234,
            "Balance" : 0,

        }

        if info['Age'] < 18 or len(str(info['Pin'])) != 4:
            print("you cannot create a account")

        else:
            print("your account has been created successfully")

            for i in info:
                print(f"{i} : {info[i]}")
            print("Please note down your account number -: ")

            Bank.data.append(info)
            Bank.update()


user = Bank()
print("press 1 for creating an account ")
print("press 2 for depositing money in bank account ")
print("press 3 for withdraw money from account ")
print("press 4 for details ")
print("press 5 for update the deatails ")
print("press 6 for deleting the account ")

check = int(input("Tell your response -: "))

if check == 1:
    user.Createaccount()

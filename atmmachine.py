class atm:
    def __init__(self,account):
        self.name=account['name']
        self.balance=account['balance']
        self.pin=account['pin']
        self.transactions=account['transactions']
    def check_balance(self):
        print(f"{self.name}your balance is {self.balance}")
       
        
    def deposite(self):
        add=int(input("enter the your amount"))
        self.balance+=add
        self.transactions.append(add)
        print(f"{self.name}your balabce is {self.balance}")

    def withdraw(self):
        add=int(input("enter the amount "))
        if self.balance<=add :
        
            
            print("insufficent balance")
        self.balance-=add
        self.transactions.append(add)
        print(f"{self.name}your  new balance {self.balance}")
            
        
    def show_transactions(self):
        print(f"{self.name}")
        for i in self.transactions:
                    print("-",i)



account=[
 {"name": "Ravi", "balance": 5000, "pin": 1234, "transactions": []},
 {"name": "Priya", "balance": 7000, "pin": 2345, "transactions": []},
 {"name": "Suresh", "balance": 10000, "pin": 3456, "transactions": []},
 {"name": "Anita", "balance": 3000, "pin": 4567, "transactions": []},
 {"name": "Kiran", "balance": 8500, "pin": 5678, "transactions": []},
 {"name": "Meena", "balance": 12000, "pin": 6789, "transactions": []},
 {"name": "Vamsi", "balance": 4500, "pin": 7890, "transactions": []},
 {"name": "Rohit", "balance": 6000, "pin": 8901, "transactions": []},
 {"name": "Sonia", "balance": 9000, "pin": 9012, "transactions": []},
 {"name": "Neha", "balance": 11000, "pin": 1122, "transactions": []}
]
user_name=input("enter the name ")
user_pin=int(input("enter the pin"))
for acc in account:    #using for loop for itrate dict
    if acc['name']==user_name and acc['pin']==user_pin:
        print("login sucessfull")
        Atm=atm(acc)
        while True:
            choose=int(input("enter the your option"))
            
            if choose==1:
                Atm.check_balance()
                    
            elif choose==2:
                Atm.deposite()
            elif choose==3:
                Atm.withdraw()

            elif choose==4:
                Atm.show_transactions()
            else :
                 print("ivalid option")
          
           
else:
    print("invalid user_name and user_pin")

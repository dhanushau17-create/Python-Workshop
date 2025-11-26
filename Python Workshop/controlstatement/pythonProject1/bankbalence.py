balance=10000
amount=int(input("enter amount :"))
if(amount>10000):
    print("balance is not sufficent")
else:
    balance=balance-amount
    print("amount debited successfully")
    print("remaining balance",balance)


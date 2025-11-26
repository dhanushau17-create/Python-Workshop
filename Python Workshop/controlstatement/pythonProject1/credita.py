balance=10000
while True:
    type=(input("credit/debit /stop:"))
    if(type=="debit"):
        debit=int(input("enter amount :"))
        if(debit>10000):
            print("balance is not sufficent")
        else:
            balance=balance-debit
            print(debit,"amount debited successfully")
            print("remaining balance",balance)

    if(type=="credit"):
        credit = int(input("credited amount :"))
        balance+=credit
        print("your new balance",balance)

    elif(type=="stop"):
        break

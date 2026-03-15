

balance=1000
history=[]
print("---welcome to python ATM---")
password=input("set a password:")
print("password succfful")
attempts=3
logged_in=False
while attempts>0:
    enter_password=input("enter your password to access atm:")
    if enter_password==password:
        print("login successfully")
        break
    else:
        attempts-=1
        print("wrong password..!")
        print("attempts left:",attempts)
if not logged_in:
        print("atm blocked...too many attempts")       

else:
        while True:
            print("---ATM MENU---")
            print("1.check balance")
            print("2.deposite")
            print("3. withdraw")
            print("4. history")
            print("5. exit")
            choice=input("enter your choice:")
            if choice=="1":
                print("your balance is:",balance)
            elif choice=="2":
                amount=int(input("enter amount to deposite:"))
                balance=balance+amount
                print("total balance:",balance)
                print("money deposite successful")
                history.append(f"deposite:,{amount}")
            elif choice=="3":
                amount=int(input("enter amount to withdarw:"))
                if amount>balance:
                    print("not enough balance!")
                else:
                    print("withdraw successful")
                    balance=balance-amount
                    print("remaing amount:",balance)
                    history.append(f"withdraw:,{amount}")
            elif choice=="4":
                print("show history:",history)
            elif choice=="5":
                print("thank you!")
                break
            else:
                print("invalid choice")
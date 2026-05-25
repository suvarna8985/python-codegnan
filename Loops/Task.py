#range Task on marks
'''while True:
    marks=int(input("enter the marks"))

    if marks in range(91,101):
        print("Grade A")
    elif marks in range(81,91):
        print("Grade B")
    elif marks in range(71,81):
        print("Grade C")
    elif marks in range(50,71):
        print("Grade D")
    else:
        print("Fail")'''

#ATM code
while True:
    account=100000
    pwd=1234
    card=input("insert the card")
    if card=="c":
        print("welcome suvarna")
        password=int(input("enter the password"))
        if password==pwd:
            option=int(input('''choose the option
                                 1.bal enq
                                 2.with draw'''))
            if option==1:
                print("acc bal is",account)
            elif option==2:
                money=int(input("enter the amount"))
                print(money)
                balance=account-money
                print("rem acc bal is",balance)
            else:
                print("Invalid option")
        else:
            print("Incorrect password")
    else:
        print("invalid card")

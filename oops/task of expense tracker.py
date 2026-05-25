# Expense tracker task

shopping=int(input("enter the cost"))
grocery=int(input("enter the cost of"))
transport=int(input("enter the cost"))
food=int(input("enter the cost of food"))
while True:
    option=int(input('''choose the option:1.shopping
                                      2.grocery
                                      3.transport
                                      4.food
                                      5.summary
                                      
                                      '''))

    if option==1:
            print("shoping cost",shopping)
    elif option==2:
            print("grocery cost",grocery)
    elif option==3:
            print("transport cost",transport)
    elif option==4:
            print("food cost",food)
    elif option==5:
            total=shopping+grocery+transport+food
            print("total cost is",total)
    else:
            print("invalid")


    
    
             

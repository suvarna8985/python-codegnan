#Train Ticket
while True:
    ticket_price=100
    gender=input("enter u r gender")
    age=int(input("enter age"))
    if gender=="male" :
        if age < 60:
            print("no discount")
            print("Full amount",ticket_price)
        else:
            print("senior citizen 30% discount")
            discount=(30/100)*ticket_price
            final_price=ticket_price-discount
            print("30% of discount is",final_price)
            
    elif gender=="female" :
        if age < 60:
            print("30% of discount")
            discount=(30/100)*ticket_price
            final_price=ticket_price-discount
            print("30% of discount is",final_price)
        
        else:
            print("higher discount")
            discount=(50/100)*ticket_price
            final_price=ticket_price-discount
            print("50% of discount is",final_price)
    else:
        print("Invalid gender")

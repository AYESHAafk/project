

while True:
    bill=float(input("enter your bill: "))
    given=float(input("enter your given amount: "))
    if bill==given:
        print("no due amount")
        
    elif given>bill:
        due=given-bill
        print("the waiter will give : ",due)
    elif given<bill:
        due=bill-given
        print("you customer to pay ",due,"more")
    i=input("do we have another customer? (yes/no)")

    if i=="no":
        break
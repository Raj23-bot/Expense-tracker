expense = {}

while True:
    print("\n1.Add")
    print("2.View")
    print("3.Total")
    print("4.Quit")

    option=int(input("Enter the option :"))

    if option ==1 :
        category=input("CATEGORY:")
        amnt=int(input("AMOUNT:"))
        expense[category] = amnt
    
    elif option ==2 :
        print(expense)

    elif option ==3 :
        total = 0
        for e in expense.values():
            total += e
        
        print("Total Expense :",total)
    elif option ==4:
        break
    else :
        print("Invalid option")









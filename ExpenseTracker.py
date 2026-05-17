# Exopense Tracker Project

expenseslist = []

print("Welcome to Expense Tracker : Reduce your expenses")

while True:
    print("\n==== MENU ====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Kharcha")
    print("4. Exit")

    choice = input("Please Enter Your Choice : ")

    # 1. ADD EXPENSE
    if(choice == "1"):
        date = input("Enter Your Date : ")
        category = input("Enter Category : ")
        description = input("More Detail : ")
        amount = float(input("Enter the Amount : "))

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenseslist.append(expense)
        print("\nDONE bro. Expense added successfully")

    # 2. VIEW ALL EXPENSES
    elif(choice == "2"):
        if(len(expenseslist) == 0):
            print("No Expenses Added")
        else:
            print("\n===== Your Expenses =====")

            count = 1
            for eachKharcha in expenseslist:
                print(f"Expense Number {count} -> {eachKharcha['date']}, {eachKharcha['category']}, {eachKharcha['description']}, {eachKharcha['amount']}")
                count = count + 1

    # 3. VIEW TOTAL SPENDING
    elif(choice == "3"):
        total = 0

        for eachKharcha in expenseslist:
            total = total + eachKharcha["amount"]

        print("\nTOTAL KHARCHA =", total)

    # 4. EXIT
    elif(choice == "4"):
        print("Thank You for using Expense Tracker")
        break

    else:
        print("Invalid Choice")
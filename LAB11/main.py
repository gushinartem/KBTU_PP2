from actions import *
import os
os.system('cls')
print("You are in my phonebook!")
while True:
    print("What do you want to do? \n1:Add\n2:Delete\n3:Change\n4:Show all\n5:Find")
    action = input("Enter the action number: ")
    match action:
        case "1":
            action = input("Do you want to add by console or file? \n1:Console\n2:File\n")
            match action:
                case "1":
                    addSomebyConsole()
                case "2":
                    csv_path = input("Enter the path to the CSV file: ")
                    addSomebyFile(csv_path)
                case _:
                    print("Invalid option. Please try again.")
        case "2":
            action = input("Do you want to delete by phone or name? \n1:Phone\n2:Name\n")
            match action:
                case "1":
                    delSomebyPhone()
                case "2":
                    delSomebyName()
                case _:
                    print("Invalid option. Please try again.") 
        case "3":
            action = input("Do you want to change by phone or name? \n1:Phone\n2:Name\n")
            match action:
                case "1":
                    changeSomebyPhone()
                case "2":
                    changeSomebyName()
                case _:
                    print("Invalid option. Please try again.")
        case "4":
            print("Here is the list:\n")
            action = input("Do you want in ascending, descending or default order? \n1:Ascending\n2:Descending\n3:All\n")
            limit = int(input("Enter the limit of rows to show(if don't want type 0): "))
            match action:
                case "1":
                    showAll("1",limit)
                case "2":
                    showAll("-1",limit)
                case "3":
                    showAll("0",limit)
                case _:
                    print("Invalid option. Please try again.")
        case "5":
            action = input("Do you want to find by phone or name? \n1:Phone\n2:Name\n")
            match action:
                case "1":
                    rows = findByPhone()
                    if rows != None:
                        for row in rows:
                            print(f"Name: {row[1]}, Phone: {row[2]}")
                    else:
                        print("No such phone number found.")
                case "2":
                    rows = findByName()
                    if rows != None:
                        for row in rows:
                            print(f"Name: {row[1]}, Phone: {row[2]}")
                    else:
                        print("No such name found.")
                case _:
                    print("Invalid option. Please try again.")
        case _:
            print("Invalid option. Please try again.")
    action = input("Do you want to continue? (yes/no): ")
    match action.lower():
        case "yes" | "y":
            os.system('cls')
            continue
        case "no" | "n":
            print("Goodbye!")
            break
        case _:
            print("Invalid option. Exiting...")
            break







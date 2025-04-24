from connect import connect
import csv
import sys

def showAll(order,  limit = 0):
    isLeft = False
    if limit != 0:
        with connect() as conn:
            cursor = conn.cursor()
            if(order == '-1'):
                cursor.execute(f"SELECT * FROM phonebook ORDER BY name DESC LIMIT %s", (limit,))
            if(order == '0'):
                cursor.execute(f"SELECT * FROM phonebook LIMIT %s", (limit,))
            if(order == '1'):
                cursor.execute(f"SELECT * FROM phonebook ORDER BY name ASC LIMIT %s", (limit,))
            rows = cursor.fetchall()
            page = 1
            for i in range(0 , len(rows) , 5):
                for k in range(i , i+5):
                    if k >= len(rows):
                        isLeft = True
                        break
                    print(f"Name: {rows[k][1]}, Phone: {rows[k][2]}")
                print(" PAGE : ", page)
                page+=1
                if isLeft:
                    print("No more rows left.")
                    print("")
                    break
                action = input("Do you want to show next 5? (y/n): ")
                match action.lower():
                    case "yes" | "y":
                        for _ in range(7):
                            sys.stdout.write('\033[F')      
                            sys.stdout.write('\033[K')
                        continue
                    case "no" | "n":
                        break
    else:
        with connect() as conn:
            cursor = conn.cursor()
            if(order == '-1'):
                cursor.execute("SELECT * FROM phonebook ORDER BY name DESC")
            if(order == '0'):
                cursor.execute("SELECT * FROM phonebook")
            if(order == '1'):
                cursor.execute("SELECT * FROM phonebook ORDER BY name ASC")
            rows = cursor.fetchall()
            page = 1
            for i in range(0 , len(rows) , 5):
                for k in range(i , i+5):
                    if k >= len(rows):
                        isLeft = True
                        break
                    print(f"Name: {rows[k][1]}, Phone: {rows[k][2]}")
                print(" PAGE : ", page)
                page+=1
                if isLeft:
                    print("No more rows left.")
                    print("")
                    break
                action = input("Do you want to show next 5? (y/n): ")
                match action.lower():
                    case "yes" | "y":
                        for _ in range(7):
                            sys.stdout.write('\033[F')      
                            sys.stdout.write('\033[K')
                        continue
                    case "no" | "n":
                        break

def delSomebyPhone():
    with connect() as conn:
        cursor = conn.cursor()
        phone = input("Enter the phone number to delete: ")
        command = f"DELETE FROM phonebook WHERE phone_number = '{phone}'"
        cursor.execute(command)
        conn.commit()
def delSomebyName():
    with connect() as conn:
        cursor = conn.cursor()
        name = input("Enter the name to delete: ")
        command = f"DELETE FROM phonebook WHERE name = '{name}'"
        cursor.execute(command)
        conn.commit()
def addSomebyConsole():
    with connect() as conn:
        cursor = conn.cursor()
        name = input("Enter the name: ")
        phone = input("Enter the phone number: ")
        if isExist(name):
            command = f"UPDATE phonebook SET phone_number = '{phone}' WHERE name = '{name}'"
            cursor.execute(command)
            conn.commit()
            return 
        command  = f"INSERT INTO phonebook (name, phone_number) VALUES ('{name}', '{phone}')"
        cursor.execute(command)
        conn.commit()
def addSomebyFile(csv_path):
    with connect() as conn:
        cursor = conn.cursor()
        with open(csv_path, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                name = row['name']
                phone_number = row['phone_number']
                command = f"INSERT INTO phonebook (name, phone_number) VALUES ('{name}', '{phone_number}')"
                cursor.execute(command)
        conn.commit()
        print("Контакты успешно импортированы из CSV!")
def changeSomebyPhone():
    with connect() as conn:
        cursor = conn.cursor()
        phone = input("Enter the phone number to change: ")
        new_name = input("Enter the new name: ")
        command = f"UPDATE phonebook SET name = '{new_name}' WHERE phone_number = '{phone}'"
        cursor.execute(command)
        conn.commit()
def changeSomebyName():
    with connect() as conn:
        cursor = conn.cursor()
        name = input("Enter the name to change: ")
        new_phone = input("Enter the new phone number: ")
        command = f"UPDATE phonebook SET phone_number = '{new_phone}' WHERE name = '{name}'"
        cursor.execute(command)
        conn.commit()
def isExist(name):
    with connect() as conn:
        cursor = conn.cursor()
        command = f"SELECT * FROM phonebook WHERE name = '{name}'"
        cursor.execute(command)
        rows = cursor.fetchall()
        if len(rows) > 0:
            return True
        else:
            return False
def findByName():
    with connect() as conn:
        cursor = conn.cursor()
        partofName = input("Enter the pattern to find: ")
        command = f"SELECT * FROM phonebook WHERE name LIKE '{partofName}%'"
        cursor.execute(command)
        rows = cursor.fetchall()
        if len(rows) > 0:
            return rows
        else:
            None
def findByPhone():
    with connect() as conn:
        cursor = conn.cursor()
        partofPhone = input("Enter the pattern to find: ")
        command = f"SELECT * FROM phonebook WHERE phone_number LIKE '{partofPhone}%'"
        cursor.execute(command)
        rows = cursor.fetchall()
        if len(rows) > 0:
            return rows
        else:
            None
def addByLoop():
    list = [
    'Aaron', '+77001230001',
    'Abel', '+77001230021',
    '', '+77001230031',#
    'Alvin', '+77001230041',
    'Arden', '+77001230051',
    'Arlo', '+77001230061',
    'Arian', '+77001230071',
    'Arman', '+77001230081',
    'Arnold', '+77001230091',
    'Arthur', '+77001230101',
    'Barry', '+77001230111',
    'Bennett', '+77001230121',
    'Braden', '+97001230131',#
    'Brandon', '87001230141',#
    'Brent', '7001230151',#
    'Bryce', '+77001230161',
    'Caden', '',#
    'Caleb', '+77001230181',
    'Carlton', '+77001230191',
    'Carson', '+77001230201',
    'Darian', '+77001230211',
    'Darnell', '+77001230221',
    'Darren', '+77001230231',
    'Darwin', '+77001230241',
    'Desmond', '+77001230251',
    'Earl', '+77001230261',
    'Elton', '+77001230271',
    'Ephraim', '+77001230281',
    'Ernest', '+77001230291',
    'Erwin', '+17001230301'#
    ]
    with connect() as conn:
        cursor = conn.cursor()
        for i in range(0, len(list),2):
            name = list[i]
            phone = list[i+1]
            if len(name) == 0 or (phone.startswith("+7") == False):
                print("Invalid name or phone number format.")
                print(f"Name: {name}, Phone: {phone}")
                continue
            command = f"INSERT INTO phonebook (name, phone_number) VALUES ('{name}', '{phone}')"
            cursor.execute(command)
        conn.commit()
from connect import connect
import csv


def showAll(order):
    with connect() as conn:
        cursor = conn.cursor()
        if(order == '-1'):
            cursor.execute("SELECT * FROM phonebook ORDER BY name DESC")
        if(order == '0'):
            cursor.execute("SELECT * FROM phonebook")
        if(order == '1'):
            cursor.execute("SELECT * FROM phonebook ORDER BY name ASC")
        rows = cursor.fetchall()
        for row in rows:
            print(f"Name: {row[1]}, Phone: {row[2]}")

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
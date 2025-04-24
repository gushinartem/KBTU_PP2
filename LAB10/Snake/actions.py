from connect import connect
from psycopg2.extras import Json
import psycopg2
def saveData(name , score , level , dict):
    if checkIfExistsInSankes(name):
        command = "UPDATE snakes SET score = %s , level = %s , data = %s WHERE name = %s"
        with connect() as conn:
            cursor = conn.cursor()
            cursor.execute(command , (score , level , Json(dict) , name))
            conn.commit()
    else:
        command = f"INSERT INTO snakes (name , score , level , data) VALUES (%s, %s , %s , %s)"
        with connect() as conn:
            cursor = conn.cursor()
            cursor.execute(command , (name , score , level , Json(dict)))
            conn.commit()
def delData(name):
    command = "DELETE FROM snakes WHERE name = %s"
    with connect() as conn:
        cursor = conn.cursor()
        cursor.execute(command , (name,))
        conn.commit()
def getData(name):
    command = "SELECT * FROM snakes WHERE name = %s"
    with connect() as conn:
        cursor = conn.cursor()
        cursor.execute(command , (name,))
        rows = cursor.fetchall()
        if len(rows) == 0:
            return None
        else:
            return rows
def topScore():
    command = "SELECT * FROM leaderboard ORDER BY score DESC"
    with connect() as conn:
        cursor = conn.cursor()
        cursor.execute(command)
        rows = cursor.fetchall()
        return rows
def checkIfExistsInleader(name):
    command = "SELECT * FROM leaderboard WHERE name = %s"
    with connect() as conn:
        cursor = conn.cursor()
        cursor.execute(command , (name,))
        rows = cursor.fetchall()
        if len(rows) == 0:
            return False
        else:
            return True
def checkIfExistsInSankes(name):
    command = "SELECT * FROM snakes WHERE name = %s"
    with connect() as conn:
        cursor = conn.cursor()
        cursor.execute(command , (name,))
        rows = cursor.fetchall()
        if len(rows) == 0:
            return False
        else:
            return True
def addToLeader(name , score , level):
    if checkIfExistsInleader(name):
        command = "SELECT * FROM leaderboard WHERE name = %s"
        with connect() as conn:
            cursor = conn.cursor()
            cursor.execute(command , (name,))
            rows = cursor.fetchall()
            if rows[0][2] < score:
                command = "UPDATE leaderboard SET score = %s , level = %s WHERE name = %s"
                with connect() as conn:
                    cursor = conn.cursor()
                    cursor.execute(command , (score , level , name))
                    conn.commit()
    else:
        command = f"INSERT INTO leaderboard (name , score , level) VALUES (%s, %s , %s)"
        with connect() as conn:
            cursor = conn.cursor()
            cursor.execute(command , (name , score , level))
            conn.commit()
# from db_connect import database
from db_connect import database
from mysql.connector import Error
def insert_patient(name, age, email, password):
    try:
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO patient (name, age, email, password)
            VALUES (%s, %s, %s, %s)
        """, (name, age, email, password))
        conn.commit()
        cursor.close()
        conn.close()
        print(" Patient inserted into database.")
    except Exception as e:
        print(" Error inserting patient:", e)

def insert_doctor(name, email, degree, specialization, password):
    try:
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO doctor (name, email, degree, specialization, password)
            VALUES (%s, %s, %s, %s, %s)
        """, (name, email, degree, specialization, password))
        conn.commit()
        cursor.close()
        conn.close()
        print(" Doctor inserted into database.")
    except Exception as e:
        print(" Error inserting doctor:", e)

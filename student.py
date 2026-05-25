import mysql.connector

# Connect Database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456789",
    database="stdregtr_db"
)

cursor = conn.cursor()

def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    dept = input("Enter Department: ")

    sql = "INSERT INTO students (name, age, department) VALUES (%s, %s, %s)"
    val = (name, age, dept)
    cursor.execute(sql, val)
    conn.commit()
    print("Student Added Successfully!")

def view_students():
    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        print(row)

def update_student():
    id = int(input("Enter Student ID to Update: "))
    new_name = input("Enter New Name: ")
    sql = "UPDATE students SET name=%s WHERE id=%s"
    cursor.execute(sql, (new_name, id))
    conn.commit()
    print("Updated Successfully!")

def delete_student():
    id = int(input("Enter Student ID to Delete: "))
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    conn.commit()
    print("Deleted Successfully!")

while True:
    print("\n1.Add 2.View 3.Update 4.Delete 5.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
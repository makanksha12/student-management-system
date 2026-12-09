import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",  
    database="student_database",
    port = 3306
    
)
cursor = db.cursor()

def add_student():
    name = input("Name:")
    age = int(input("Age:"))
    course = input("Course:")
    email = input("Email:")
    cursor.execute("INSERT INTO STUDENTS(name,age,course,email) VALUES(%s, %s, %s, %s)", (name, age, course, email))
    db.commit()
    print("Student added successfully!")


def view_students():
    cursor.execute("select * from students")
    for row in cursor.fetchall():
        print(row)

def update_student():
    id = int(input("Enter the student ID to update:"))
    # Get the old values first
    cursor.execute("select name,age,course,email from students where id =%s",(id,))
    old = cursor.fetchone()
    if old is None:
        print("Student not Found.")
        return
    old_name, old_age , old_course, old_email = old

    # Ask for new values (Enter = keep old value)
    name = input(f"New name [{old_name}]: ") or old_name
    age = input(f"New age [{old_age}]: ") or old_age
    email = input(f"New email [{old_email}]: ") or old_email
    course = input(f"New course [{old_course}]: ") or old_course

    cursor.execute(
        "UPDATE students SET name = %s, age = %s, email = %s, course = %s WHERE id = %s",
        (name, int(age), email, course, id)
    )
    db.commit()
    print("Student updated successfully!")

def search_student():
    name = input("Enter the student name to search:")
    cursor.execute("select * from students where name like %s",("%" + name + "%",))
    for row in cursor.fetchall():
        print(row)


def delete_student():
    id = int(input("Enter the student ID to delete:"))
    cursor.execute("delete from students where id = %s", (id,))
    db.commit()
    print("Student deleted successfully!")


while True:
    print("\n1.Add Student\n2.View Students\n3.Update Student\n4.Search Student\n5.Delete Student\n6.Exit")
    choice = int(input("Enter your choice:"))
    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        update_student()
    elif choice == 4:
        search_student()
    elif choice == 5:
        delete_student()
    elif choice == 6:
        break
    else:
        print("Invalid choice. please try again.")

    

from db import connect_db

def add_student():
    conn = connect_db()
    cursor = conn.cursor()

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    department = input("Enter Department: ")
    email = input("Enter Email: ")

    query = """
    INSERT INTO students (name, age, department, email)
    VALUES (%s, %s, %s, %s)
    """
    values = (name, age, department, email)

    try:
        cursor.execute(query, values)
        conn.commit()
        print("✅ Student added successfully!")
    except Exception as e:
        print("❌ Error:", e)

    conn.close()


def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    print("\n--- Student Records ---")
    for row in records:
        print(f"ID: {row[0]}, Name: {row[1]}, Age: {row[2]}, Dept: {row[3]}, Email: {row[4]}")

    conn.close()


def update_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter Student ID to update: "))
    new_department = input("Enter new Department: ")

    query = "UPDATE students SET department = %s WHERE id = %s"
    values = (new_department, student_id)

    cursor.execute(query, values)
    conn.commit()

    if cursor.rowcount == 0:
        print("Invalid ID")
    else:
        print("Student updated successfully!")
    conn.close()


def delete_student():
    conn = connect_db()
    cursor = conn.cursor()

    student_id = int(input("Enter Student ID to delete: "))

    query = "DELETE FROM students WHERE id = %s"
    cursor.execute(query, (student_id,))
    conn.commit()

    if cursor.rowcount == 0:
        print("Invalid ID")
    else:
        print("Student deleted successfully!")
    conn.close()


def menu():
    while True:
        print("\n====== Student Management System ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    menu()



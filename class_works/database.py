import sqlite3

# name = input("Enter your name: ")
# print(name)

def create_tables(connection):
    if __name__ == '__main__':
        connection = sqlite3.connect("database.db")
        # для начала нужно создать таблицу
        connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
             id INTEGER PRIMARY KEY,
             name TEXT,
             age INTEGER,
             city TEXT
        )
        """)

def add_student(connection, name, age, city):
    print(f"внутри add_student {name, age, city}")
    connection.execute("""
        INSERT INTO students (name, age, city) VALUES
        (?, ?, ?)
        """, (name, age, city)
    )

# CRUD - create, read, update, delete
def get_all_students(connection):
    # to_return = connection.execute(
    #     "SELECT * FROM students"
    # ).fetchall()

    to_return = connection.execute("""
    SELECT name, id FROM students
    """).fetchall()
    return to_return

def get_student(connection, student_id):
    to_return = connection.execute("""
    SELECT * FROM students WHERE id = ?
    """, (student_id,)
    ).fetchone()
    return to_return

def get_student_by_name(connection, name):
    to_return = connection.execute("""
    SELECT * FROM students WHERE name = ?
    """, (name,)
    ).fetchall()
    return to_return

def delete_student(connection, student_id):
    connection.execute("""
    DELETE FROM students WHERE id = ?
    """, (student_id,)
    )
    connection.commit()

def update_student(
        connection, student_id, name, age, city):
    connection.execute(""" UPDATE students
    SET name = ?, age = ?, city = ? WHERE id = ?
    """, (name, age, city, student_id,))
    connection.commit()



if __name__ == '__main__':
    conn = sqlite3.connect("database.db")
    # для начала нужно создать таблицу
    create_tables(conn)


    #добавим данные
    add_student(conn, 'Yasmina', 16, 'Bishkek')
    add_student(conn, 'Irada', 17, 'Bishkek')
    add_student(conn, 'Zalkar', 25, 'Karakol')
    add_student(conn, 'Damir', 45, 'Sokylyk')
    add_student(conn, 'Ali', 20, 'Bishkek')

    result = get_all_students(conn)
    print(result)
    for row in result:
        print(row)

    my_student = get_student(conn, 2)
    my_students = get_student_by_name(conn,'Yasmina')

    #delete
    print("===удаление===")
    delete_student(conn, 1)

    #update
    update_student(conn, 5, 'Amina', 16, 'Bishkek')
    print(my_student)

    print(my_students)

    #connection.commit()

    conn.close()



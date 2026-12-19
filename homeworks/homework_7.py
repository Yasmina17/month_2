import sqlite3

def create_tables(connection):
    if __name__ == '__main__':
        connection = sqlite3.connect("database.db")
    connection.execute("""
        CREATE TABLE IF NOT EXISTS books (
             name TEXT,
             author TEXT,
             publication_year INTEGER,
             genre TEXT,
             number_of_pages INTEGER,
             number_of_copies INTEGER
        )
        """)

def add_books(connection):
    books = [
        ("Мастер и Маргарита", "Булгаков", 1987, "Роман", 600, 3),
        ("Преступление и наказание", "Фёдор Достоевский", 1866, "Роман", 600, 3),
        ("Война и мир", "Лев Толстой", 1869, "Роман", 1300, 4),
        ("Евгений Онегин", "Александр Пушкин", 1833, "Роман в стихах", 320, 6),
        ("Горе от ума", "Александр Грибоедов", 1825, "Комедия", 160, 4),
        ("Мёртвые души", "Николай Гоголь", 1842, "Поэма", 350, 5),
        ("Отцы и дети", "Иван Тургенев", 1862, "Роман", 288, 3),
        ("Герой нашего времени", "Михаил Лермонтов", 1840, "Роман", 240, 4),
        ("Тихий Дон", "Михаил Шолохов", 1940, "Роман", 1500, 2),
        ("Обломов", "Иван Гончаров", 1859, "Роман", 480, 3)]

    for book in books:
         connection.execute("""
             INSERT INTO books (name, author, publication_year,
                    genre, number_of_pages, number_of_copies)
         VALUES (?, ?, ?, ?, ?, ?)
     """, book)

    connection.commit()

def show_books(connection):
    books = connection.execute("SELECT * FROM books").fetchall()

    for book in books:
        print(book)

    create_tables(connection)
    add_books(connection)
    show_books(connection)

    connection.close()
import sqlite3
import datetime
import random
import csv
import os

# =============== ЗАДАНИЕ 1 ===============
print("\n=== ЗАДАНИЕ 1: Топ-10 фильмов ===")

top_movies = [
    ('Побег из Шоушенка', 9.3, 1994, 'Фрэнк Дарабонт', 'драма'),
    ('Крёстный отец', 9.2, 1972, 'Фрэнсис Форд Коппола', 'криминал'),
    ('Крёстный отец 2', 9.0, 1974, 'Фрэнсис Форд Коппола', 'криминал'),
    ('Тёмный рыцарь', 9.0, 2008, 'Кристофер Нолан', 'боевик'),
    ('12 разгневанных мужчин', 9.0, 1957, 'Сидни Люмет', 'драма'),
    ('Список Шиндлера', 9.0, 1993, 'Стивен Спилберг', 'драма'),
    ('Властелин колец: Возвращение короля', 9.0, 2003, 'Питер Джексон', 'фэнтези'),
    ('Криминальное чтиво', 8.9, 1994, 'Квентин Тарантино', 'криминал'),
    ('Хороший, плохой, злой', 8.8, 1966, 'Серджио Леоне', 'вестерн'),
    ('Бойцовский клуб', 8.8, 1999, 'Дэвид Финчер', 'драма')
]

conn = sqlite3.connect('mydb.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS movies (название TEXT, рейтинг REAL, год INTEGER, режиссер TEXT, жанр TEXT)')
cursor.execute('DELETE FROM movies')
cursor.executemany('INSERT INTO movies VALUES (?,?,?,?,?)', top_movies)
conn.commit()

cursor.execute('SELECT * FROM movies')
for movie in cursor.fetchall():
    print(f"{movie[0]} - {movie[1]}")
conn.close()

# =============== ЗАДАНИЕ 2 ===============
print("\n=== ЗАДАНИЕ 2: Топ-25 книг BBC ===")

books_data = [
    (1, 'Джон', 'Толкин', 'Властелин колец', 'Великобритания'),
    (2, 'Лев', 'Толстой', 'Война и мир', 'Россия'),
    (3, 'Фёдор', 'Достоевский', 'Преступление и наказание', 'Россия'),
    (4, 'Михаил', 'Булгаков', 'Мастер и Маргарита', 'Россия'),
    (5, 'Виктор', 'Гюго', 'Отверженные', 'Франция'),
    (6, 'Эрнест', 'Хемингуэй', 'Старик и море', 'США')
]

conn = sqlite3.connect('mybooks.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS books (id INTEGER, имя_автора TEXT, фамилия_автора TEXT, название_романа TEXT, страна TEXT)')
cursor.execute('DELETE FROM books')
cursor.executemany('INSERT INTO books VALUES (?,?,?,?,?)', books_data)
conn.commit()

cursor.execute("SELECT * FROM books WHERE страна NOT IN ('США', 'Великобритания')")
for book in cursor.fetchall():
    print(f"{book[0]} - {book[1]} {book[2]}, {book[3]}, {book[4]}")
conn.close()

# =============== ЗАДАНИЕ 3 ===============
print("\n=== ЗАДАНИЕ 3: Аптека ===")

medicines = [
    ('Парацетамол', 'таблетки 500мг', 'Верофарм', 45.50),
    ('Парацетамол', 'сироп 100мл', 'Фармстандарт', 89.90),
    ('Парацетамол', 'суппозитории 250мг', 'Нижфарм', 67.30),
    ('Нурофен', 'таблетки 200мг', 'Reckitt Benckiser', 156.80),
    ('Нурофен', 'суспензия 150мл', 'Reckitt Benckiser', 198.50)
]

conn = sqlite3.connect('pharmacy.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS medicines (name TEXT, form TEXT, manufacturer TEXT, price REAL)')
cursor.execute('DELETE FROM medicines')
cursor.executemany('INSERT INTO medicines VALUES (?,?,?,?)', medicines)
conn.commit()

name = input("Введите название препарата: ")
cursor.execute("SELECT * FROM medicines WHERE name=?", (name,))
found = cursor.fetchall()
if found:
    for med in found:
        print(f"{med[1]} - {med[2]} - {med[3]} руб.")
else:
    print("Препарат не найден")
conn.close()

# =============== ЗАДАНИЕ 4 ===============
print("\n=== ЗАДАНИЕ 4: Магазин одежды ===")

brands = ['Nike', 'Adidas', 'Puma', 'Zara', 'H&M']
sizes = ['S', 'M', 'L', 'XL']
colors = ['красный', 'синий', 'черный', 'белый']

conn = sqlite3.connect('clothing.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS t_shirts (бренд TEXT, размер TEXT, цена REAL, цвет TEXT)')
cursor.execute('DELETE FROM t_shirts')
shirts = []
for i in range(20):
    shirts.append((
        random.choice(brands),
        random.choice(sizes),
        round(random.uniform(20, 150), 2),
        random.choice(colors)
    ))
cursor.executemany('INSERT INTO t_shirts VALUES (?,?,?,?)', shirts)
conn.commit()
cursor.execute("SELECT * FROM t_shirts WHERE размер='L' AND цена<100 AND цвет!='красный'")
for shirt in cursor.fetchall():
    print(f"{shirt[0]}, {shirt[1]}, ${shirt[2]}, {shirt[3]}")
conn.close()

# =============== ЗАДАНИЕ 5 ===============
print("\n=== ЗАДАНИЕ 5: Импорт из CSV ===")

with open('movies.csv', 'w', encoding='utf-8') as f:
    f.write("Название,Рейтинг,Год,Режиссер,Жанр\n")
    f.write("Темный рыцарь,9.0,2008,Кристофер Нолан,боевик\n")
    f.write("Властелин колец,8.8,2001,Питер Джексон,фэнтези\n")
    f.write("Начало,8.8,2010,Кристофер Нолан,фантастика\n")
    f.write("Матрица,8.7,1999,Вачовски,фантастика\n")

conn = sqlite3.connect('mymovies.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS movies (название TEXT, рейтинг REAL, год INTEGER, режиссер TEXT, жанр TEXT)')
cursor.execute('DELETE FROM movies')

with open('movies.csv', 'r', encoding='utf-8') as f:
    next(f)
    for line in f:
        data = line.strip().split(',')
        cursor.execute('INSERT INTO movies VALUES (?,?,?,?,?)',
                      (data[0], float(data[1]), int(data[2]), data[3], data[4]))
conn.commit()

cursor.execute("SELECT * FROM movies WHERE рейтинг>8.5 AND год>1999")
for movie in cursor.fetchall():
    print(f"{movie[0]} {movie[1]} {movie[2]}")
conn.close()
os.remove('movies.csv')

# =============== ЗАДАНИЕ 6 ===============
print("\n=== ЗАДАНИЕ 6: Сотрудники и опыт ===")

employees = [
    ('Иван', 'Петров', '2021-01-01'),
    ('Сергей', 'Морозов', '2018-03-15'),
    ('Дмитрий', 'Терентьев', '2018-06-20'),
    ('Анна', 'Смирнова', '2021-06-01'),
    ('Ольга', 'Попова', '2019-11-10')
]

conn = sqlite3.connect('company.db')
cursor = conn.cursor()
cursor.execute('DROP TABLE IF EXISTS employees')
cursor.execute('CREATE TABLE IF NOT EXISTS employees (first_name TEXT, last_name TEXT, hire_date TEXT)')
cursor.execute('DELETE FROM employees')
cursor.executemany('INSERT INTO employees VALUES (?,?,?)', employees)
conn.commit()

def get_experience(date):
    hire = datetime.datetime.strptime(date, '%Y-%m-%d').date()
    today = datetime.date.today()
    return (today.year - hire.year) * 12 + today.month - hire.month

cursor.execute('SELECT * FROM employees')
emps = []
for e in cursor.fetchall():
    exp = get_experience(e[2])
    emps.append((e[0], e[1], exp))

emps.sort(key=lambda x: x[2], reverse=True)
for e in emps:
    print(f"{e[0]} {e[1]} - {e[2]} мес.")
conn.close()

# =============== ЗАДАНИЕ 7 ===============
print("\n=== ЗАДАНИЕ 7: Калькулятор калорий ===")

products = [
    ('овсянка', 88), ('молоко', 64), ('гречка', 110),
    ('рис', 116), ('курица', 165), ('яблоко', 52)
]

conn = sqlite3.connect('calories.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS products (name TEXT, calories INTEGER)')
cursor.execute('DELETE FROM products')
cursor.executemany('INSERT INTO products VALUES (?,?)', products)
conn.commit()

data = input("Введите продукты и вес (овсянка:30, молоко:250): ")
total = 0
for item in data.split(','):
    name, weight = item.strip().split(':')
    cursor.execute("SELECT calories FROM products WHERE name=?", (name.strip(),))
    res = cursor.fetchone()
    if res:
        total += (res[0] / 100) * int(weight)

print(f"Калорийность: {total:.2f} ккал")
conn.close()

# =============== ЗАДАНИЕ 8 ===============
print("\n=== ЗАДАНИЕ 8: Исправление оценок ===")

conn = sqlite3.connect('exams.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS math (student TEXT, group_name TEXT, grade INTEGER)')
cursor.execute('DELETE FROM math')

students = [
    ('Иван Петров', 'b23', 4),
    ('Анна Смирнова', 'b23', 4),
    ('Петр Сидоров', 'b23', 3),
    ('Елена Новикова', 'b32', 5)
]
cursor.executemany('INSERT INTO math VALUES (?,?,?)', students)
conn.commit()
print("До:", cursor.execute("SELECT * FROM math WHERE group_name='b23'").fetchall())
cursor.execute("UPDATE math SET grade = grade - 1 WHERE group_name='b23'")
conn.commit()
print("После:", cursor.execute("SELECT * FROM math WHERE group_name='b23'").fetchall())
conn.close()
# =============== ЗАДАНИЕ 9 ===============
print("\n=== ЗАДАНИЕ 9: Время в CRM ===")

conn = sqlite3.connect('retailcompany.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS workload (employee TEXT, date TEXT, time_in TEXT, time_out TEXT)')
cursor.execute('DELETE FROM workload')

data = [
    ('Иванов', '2023-06-01', '09:00', '18:00'),
    ('Иванов', '2023-06-02', '08:30', '17:30'),
    ('Петров', '2023-06-01', '10:00', '19:00'),
    ('Петров', '2023-06-02', '09:30', '18:30'),
    ('Сидоров', '2023-06-01', '08:00', '20:00'),
    ('Сидоров', '2023-06-02', '08:15', '19:45')
]
cursor.executemany('INSERT INTO workload VALUES (?,?,?,?)', data)
conn.commit()

times = {}
cursor.execute('SELECT * FROM workload')
for row in cursor.fetchall():
    emp = row[0]
    in_h, in_m = map(int, row[2].split(':'))
    out_h, out_m = map(int, row[3].split(':'))
    minutes = (out_h * 60 + out_m) - (in_h * 60 + in_m)
    times[emp] = times.get(emp, 0) + minutes

for emp, minutes in times.items():
    hours = minutes / 60
    if hours > 95:
        print(f"{emp}: {hours:.1f} часов")
conn.close()

# =============== ЗАДАНИЕ 10 ===============
print("\n=== ЗАДАНИЕ 10: Удаление дубликатов ===")

conn = sqlite3.connect('sales.db')
cursor = conn.cursor()
cursor.execute('CREATE TABLE IF NOT EXISTS cars (brand TEXT, model TEXT, price REAL)')
cursor.execute('DELETE FROM cars')

cars = [
    ('Toyota', 'Camry', 25000),
    ('toyota', 'camry', 25000),  # дубликат
    ('BMW', 'X5', 55000),
    ('bmw', 'x5', 55000),        # дубликат
    ('Audi', 'A6', 45000)
]
cursor.executemany('INSERT INTO cars VALUES (?,?,?)', cars)
conn.commit()

print("Все записи:", cursor.execute('SELECT * FROM cars').fetchall())

cursor.execute('''
    SELECT * FROM cars 
    WHERE rowid NOT IN (
        SELECT MIN(rowid) 
        FROM cars 
        GROUP BY LOWER(brand), LOWER(model), price
    )
''')
dups = cursor.fetchall()
print("Дубликаты:", dups)

answer = input("Удалить дубликаты? (yes/no): ")
if answer == 'yes':
    cursor.execute('''
        DELETE FROM cars 
        WHERE rowid NOT IN (
            SELECT MIN(rowid) 
            FROM cars 
            GROUP BY LOWER(brand), LOWER(model), price
        )
    ''')
    conn.commit()
    print("После удаления:", cursor.execute('SELECT * FROM cars').fetchall())
conn.close()

print("\n=== ВСЕ ЗАДАНИЯ ВЫПОЛНЕНЫ ===")

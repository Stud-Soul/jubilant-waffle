import sqlite3
con = sqlite3.connect('sales.db')
cursor = con.cursor()
# Находим дубликаты
cursor.execute('''
    SELECT brand, model, engine_volume, max_speed, price, COUNT(*) FROM i
    GROUP BY LOWER(brand), LOWER(model), engine_volume, max_speed, price
    HAVING COUNT(*) > 1
''')
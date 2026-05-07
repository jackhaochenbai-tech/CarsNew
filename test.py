import sqlite3

db = sqlite3.connect('cars.db')
cursor = db.cursor()
sql = "SELECT * FROM car;"
cursor.execute(sql)
results = cursor.fetchall()
print(results)

for car in results:
    print(f"Car: {car[1]} Top Speed: {car[2]}")
db.close()
import sqlite3

DATABASE = 'cars.db'

def print_all_cars():
    speed = input('What speed: ')
    with sqlite3.connect(DATABASE) as db:
        db = sqlite3.connect('cars.db')
        cursor = db.cursor()
        sql = "SELECT car_name, top_speed FROM car WHERE top_speed > ?;"
        cursor.execute(sql, (speed,))
        results = cursor.fetchall()

        for car in results:
            print(f"Car: {car[1]} Top Speed: {car[2]}")

if __name__ == "__main__":
    print("hello")
import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",        # XAMPP default user
    password="",        # XAMPP defaultda bo‘sh
    database="ai_image_generator"
)

cursor = db.cursor(dictionary=True)
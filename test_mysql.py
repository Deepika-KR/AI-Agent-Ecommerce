
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

try:
    connection = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE"),
    )

    print("MySQL connection successful!")

    cursor = connection.cursor()
    cursor.execute("SHOW TABLES")

    print("Tables in database:")
    for table in cursor.fetchall():
        print(table[0])

    cursor.close()
    connection.close()

except mysql.connector.Error as error:
    print("MySQL connection failed:", error)

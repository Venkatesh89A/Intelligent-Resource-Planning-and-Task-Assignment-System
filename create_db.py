import pymysql

connection = pymysql.connect(host='localhost', user='root', password='venky@234112V')
try:
    with connection.cursor() as cursor:
        cursor.execute("CREATE DATABASE IF NOT EXISTS resource_db")
    print("Database 'resource_db' created or already exists.")
finally:
    connection.close()

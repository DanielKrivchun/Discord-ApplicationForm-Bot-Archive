import mysql.connector
import os
from mysql.connector import Error

host1 = "application-form-db.casd7ada829.us-east-4.rds.amazonaws.com"
database1 = "FormDB"
user1 = "admin"
password1 = os.getenv("DB_PASSWORD")
# connect to the database
try:
  connection = mysql.connector.connect(host=host1,
                                       database=database1,
                                       user=user1,
                                       password=password1,
                                       autocommit=True,
                                       port=3306)

  # if connection.is_connected():
  db_Info = connection.get_server_info()
  print("Connected to MySQL Server: ", db_Info)
  cursor = connection.cursor()
  cursor.execute("select database();")
  record = cursor.fetchone()
  print("You're connected to database: ", record)

except Error as e:
  print("Error while connecting to MySQL: ", e)
  

if connection.is_connected():
  cursor.close()
  connection.close()
  print("MySQL connection is closed")

from flask import Flask, jsonify, render_template, request
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

try:
  connection = mysql.connector.connect(
    host='application-form-db.cesry9a71xly.us-east-2.rds.amazonaws.com',
    database='applicationFormDB',
    user='admin',
    password=os.getenv('DB_PASSWORD'),
    port=3306,
    autocommit=True)
  if connection.is_connected():
    db_Info = connection.get_server_info()
    print("Connected to MySQL Server", db_Info)
    cursor = connection.cursor()
    cursor.execute("select database();")
    record = cursor.fetchone()
    print("You're connected to database: ", record)
except Error as e:
  print("Error while connecting to MySQL", e)


@app.route('/')
def index():
  hello = {'message': 'Hello from Daniel'}
  return jsonify(hello)


@app.route('/success', methods=['POST'])
def displayText():
  print("Request recieved")

  data = request.get_json()
  textToDisplay = data.get('textToDisplay')

  print("text: ", textToDisplay)

  if textToDisplay == "error":
    error_message = "An error occurred"
    return jsonify({'error': error_message})

  results = []

  '''if textToDisplay == 'whole':
    cursor.execute("SELECT * FROM nascent")
  elif textToDisplay == 'recentDate':
    cursor.execute("SELECT * FROM {table_name} ORDER BY {datetime column} DESC;")
  elif textToDisplay == 'oldestDate':
    cursor.execute("SELECT * FROM {table_name} ORDER BY {datetime column} ASC;")
  elif textToDisplay == 'alphabetic':
    cursor.execute("SELECT * FROM {table_name} ORDER BY {username} ASC;")
  elif textToDisplay == 'reverseAlphabetic':
    cursor.execute("SELECT * FROM {table_name} ORDER BY {username} DESC;")
  else:
    print("INCORRECT INPUT")
    '''
  

  cursor.execute("SELECT * FROM address_book")
  rows = cursor.fetchall()

  for row in rows:
    result = {
      'Datetime': row[0],
      'User': row[1],
      'Q1': row[2],
      'Q2': row[3],
      'Q3': row[4],
      'Q4': row[5],
      'Q5': row[6],
    }
    results.append(result)

  print("Results: ", results)
  return jsonify({'results': results})


if __name__ == '__main__':
  app.run(host='0.0.0.0', port=5000)
#81

if connection.is_connected():
  cursor.close()
  connection.close()
  print("MySQL connection is closed")

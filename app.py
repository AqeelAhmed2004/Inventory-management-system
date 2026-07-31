from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    return "hello inventory items"

@app.route("/database")
def database():
    db = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Abc#1234",
        database = "shop_inventory"
    )
    if db.is_connected():
        print("database connect successfully")
    curser = db.cursor()
app.run(debug=True)
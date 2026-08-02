from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Abc#1234",
        database = "shop_inventory"
    )
if db.is_connected():
    print("database connect successfully")
curser = db.cursor()


@app.route("/")
def home():
    return render_template("home.html")

app.run(debug=True)
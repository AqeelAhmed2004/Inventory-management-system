from flask import Flask, render_template, request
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
def product_Form():
    curser.execute("Select product_id, product_name from product;")
    products = curser.fetchall()
    return products
def join_table():
    curser.execute("""select product.product_id, product.product_name, product.product_category,
               product.product_price , inventory.product_quantity from product inner join inventory 
               on product.product_id = inventory.product_id;""")
    dashboard = curser.fetchall()
    return dashboard



@app.route("/")
def home():
    products = product_Form()
    return render_template("home.html", products=products)

@app.route("/dashboard")
def Dashboard():
    dashboard = join_table()
    return render_template("dashboard.html", table = dashboard)

@app.route("/form", methods = ["POST"])
def form():
    products = request.form.getlist("product_name")
    quantity = request.form.getlist("quantity")
    id_quantity = list(zip(products, quantity))
app.run(debug=True)


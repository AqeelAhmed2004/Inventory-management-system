from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

#DataBase Connection
db = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Abc#1234",
        database = "shop_inventory"
    )
if db.is_connected():
    print("database connect successfully")
curser = db.cursor()

# functions 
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
def update_db(id, quantity):
    query = "update inventory set product_quantity=product_quantity-%s where product_id = %s"
    curser.execute(query, (quantity, id))
    db.commit()
def name_price(id):
    query = "Select product_name, product_price from product where id = %s"
    result = curser.execute(query, (id))
    return result

# Routes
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
    print(id_quantity)
    for product in id_quantity:
        update_db(product[0], product[1])
    
    Bill_table = []
    for product in id_quantity:
        id = product[0]
        quantity = product[1]
        name_price = name_price(id)
        product_name, product_price = name_price
        Bill_table.append({
            "id" : id,
            "name" : product_name,
            "price": product_price,
            "quantity" : quantity,
            "total_price" : quantity * product_price 
        })
        total_bill_price = 0
        for product_detail in Bill_table:
            total_bill_price = total_bill_price + product_detail["total_price"]
            
    return render_template("bill.html", table = Bill_table, total_bill = total_bill_price)
app.run(debug=True)


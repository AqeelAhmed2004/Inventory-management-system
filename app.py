from flask import Flask, render_template, request
import mysql.connector
import ast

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
def name_price_fun(id):
    query = "Select product_name, product_price from product where product_id = %s"
    curser.execute(query, (id,))
    result = curser.fetchone()
    return result
def khata():
    curser.execute("select name from khata_table;")
    khata_name_list = curser.fetchall()
    return khata_name_list
def khata_add(name , bill):
    query = "update khata_table set price=price+%s where name=%s;"
    curser.execute(query,(int(bill), name))
    db.commit()
def  new_khata_add(name_new, total_bill):
    query = "Insert into khata_table values (%s, %s);"
    curser.execute(query, (name_new,total_bill))
    db.commit()
def khata_table():
    curser.execute("select * from khata_table;")
    Result = curser.fetchall()
    return Result
    
    
# Routes
@app.route("/")
def home():
    products = product_Form()
    return render_template("home.html", products=products)

@app.route("/form", methods = ["POST"])
def form():
    products = request.form.getlist("product_name")
    quantity = request.form.getlist("quantity") #it return strings not integer in list
    id_quantity = list(zip(products, quantity))
    
    Bill_table = []
    for product in id_quantity:
        id = product[0]
        quantity = product[1]
        name_price = name_price_fun(id)
        product_name, product_price = name_price
        Bill_table.append({
            "id" : id,
            "name" : product_name,
            "price": product_price,
            "quantity" : quantity,
            "total_price" : int(quantity) * product_price 
        })
        total_bill_price = 0
        for product_detail in Bill_table:
            total_bill_price = total_bill_price + int(product_detail["total_price"])
        khata_name = khata()
        
    for product in id_quantity:
        id = product[0]
        quantity = product[1]
        update_db(id, quantity)
            
        
    return render_template("bill.html", table = Bill_table, total_bill = total_bill_price, khata_name = khata_name)
@app.route("/payment_done")
def Payment():
    products = product_Form()
    return render_template("home.html", products=products)

@app.route("/khata", methods =  ["POST"])
def khata_form():
    name_exist = request.form.get("khata_name_drop_down")
    name_new = request.form.get("khata_name_text")
    total_bill = int(request.form.get("total_bill"))
    if name_exist:
        khata_add(name_exist, total_bill)
    else:
        new_khata_add(name_new, total_bill)
    products = product_Form()
    return render_template("home.html", products = products)


@app.route("/dashboard")
def Dashboard():
    product_table = join_table()
    khata_member_table = khata_table()
    return render_template("dashboard.html", table = product_table, khata = khata_member_table)
    

app.run(debug=True)


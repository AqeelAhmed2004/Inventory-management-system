from flask import Flask, render_template, request, session
import mysql.connector
import ast
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

app = Flask(__name__)
app.secret_key = "my-secret-key"
#DataBase Connection
db = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Abc#1234",
        database = "shop_inventory"
    )
if db.is_connected():
    print("database connect successfully")
curser = db.cursor(buffered=True)

# functions 
def product_Form():
    curser.execute("Select product_id, product_name from product;")
    products = curser.fetchall()
    return products

def join_table():
    curser.execute("""select product.product_id, product.product_name, product.product_category, product.product_purchase_price,
               product.product_selling_price , inventory.product_quantity from product left join inventory 
               on product.product_id = inventory.product_id;""")
    dashboard = curser.fetchall()
    return dashboard

def search_product(product):
    curser.execute("""select product.product_id, product.product_name, product.product_category,product.product_purchase_price,
               product.product_selling_price , inventory.product_quantity from product left join inventory 
               on product.product_id = inventory.product_id where product.product_name like %s;""",("%" + product + "%",))
    dashboard = curser.fetchall()
    return dashboard

def update_db(id, quantity):
    query = "update inventory set product_quantity=product_quantity-%s where product_id = %s"
    curser.execute(query, (quantity, id))
    db.commit()
def name_selling_purchasing_fun(id):
    query = "Select product_name, product_selling_price, product_purchase_price from product where product_id = %s"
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
def search_khata(khata):
    curser.execute("select * from khata_table where name like %s;", ("%" +khata+ "%",))
    Result = curser.fetchall()
    return Result
def  sales_update(sale):
    query = "Insert into sales values (%s, DEFAULT);"
    curser.execute(query, (sale,))
    db.commit()
def profit_update(profit):
    query = "Insert into profit values (%s, DEFAULT);"
    curser.execute(query, (profit,))
    db.commit()
def sale_average():
    curser.execute("select avg(sales) from sales;")
    result = curser.fetchone()
    return result
def sales_table():
    query  = "select * from sales;"
    curser.execute(query)
    result = curser.fetchall()
    return result
def category():
    query = "select count(distinct product_category) from product;"
    curser.execute(query)
    result = curser.fetchone()
    return result
def  product_counting():
    query = "select count(distinct product_name) from product;"
    curser.execute(query)
    result = curser.fetchone()
    return result
def total_pricing():
    query = "select sum(p.product_selling_price * i.product_quantity) from product as p join inventory as i on p.product_id = i.product_id;"
    curser.execute(query)
    result = curser.fetchone()
    return result
def bar_graph():
    sale = sales_table()
    sales = []
    # Get last 10 sales
    for i in sale[-10:]:
        sales.append(i[0])
    print(sales)
    num = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    plt.bar(num, sales, color  = "purple", width=0.4)
    plt.xlabel("Last 10 Sales")
    plt.ylabel("Sales")
    plt.savefig("static/images/graphs/image1.png")
    plt.close()
def add_product_in_db(id, name, cat, price):
    query = "insert into product values (%s, %s, %s, %s);"
    curser.execute(query, (id, name, cat, price))
    db.commit()
def add_quantity_in_db(id, quantity):
    query = "UPDATE inventory SET product_quantity = product_quantity + %s WHERE product_id = %s"
    curser.execute(query, (quantity, id))

    if curser.rowcount == 0:
        query = "INSERT INTO inventory (product_id, product_quantity)VALUES (%s, %s)"
        curser.execute(query, (id, quantity))

    db.commit()
def del_prod(product_id):
    query_inventory = "delete from inventory where product_id = %s;"
    curser.execute(query_inventory, (product_id,))
    query_product = "delete from product where product_id = %s;"
    curser.execute(query_product,(product_id,))
    db.commit
def khata_members():
    query = "select * from khata_table;"
    curser.execute(query)
    result = curser.fetchall()
    return result
def khata_payment(name, price):
    query = "update khata_table set price=price-%s where name = %s;"
    curser.execute(query, (price, name))
    db.commit()
def khatadel(name):
    query = "delete from khata_table where name = %s;"
    curser.execute(query, (name,))
    db.commit()
def khata_addition(name):
    query = "Insert into khata_table values (%s, 0);"
    curser.execute(query, (name,))
    db.commit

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
    session["id_quantity"] = id_quantity
    Bill_table = []
    for product in id_quantity:
        id = product[0]
        quantity = product[1]
        name_price = name_selling_purchasing_fun(id)
        product_name, selling_price, purchasing_price = name_price
        Bill_table.append({
            "id" : id,
            "name" : product_name,
            "selling_price": selling_price,
            "purchasing_price": purchasing_price,
            "quantity" : quantity,
            "total_price_each" : int(quantity) * selling_price,
            "total_purchasing_each" : int(quantity) * purchasing_price 
        })
    total_bill_price = 0
    for product_detail in Bill_table:
        total_bill_price = total_bill_price + int(product_detail["total_price_each"])
    session["total_bill_price"] = total_bill_price
    total_purchasing_amount = 0
    for product_detail in Bill_table:
        total_purchasing_amount = total_purchasing_amount + int(product_detail["total_purchasing_each"])
    session["total_purchasing_amount"] = total_purchasing_amount
    khata_name = khata()
    total_profit = total_bill_price - total_purchasing_amount

    return render_template("bill.html", table = Bill_table, total_bill = total_bill_price, total_profit = total_profit, khata_name = khata_name)

@app.route("/payment_done")
def Payment():
    products = product_Form()
    id_quantity = session.get("id_quantity")
    for product in id_quantity:
        id = product[0]
        quantity = product[1]
        update_db(id, quantity)
    sale = session.get("total_bill_price")
    sales_update(sale)
    profit = session.get("total_purchasing_amount")
    profit_update(profit)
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
    id_quantity = session.get("id_quantity")
    for product in id_quantity:
        id = product[0]
        quantity = product[1]
        update_db(id, quantity)
    sale = session.get("total_bill_price")
    sales_update(sale)
    profit = session.get("total_purchasing_amount")
    profit_update(profit)
    products = product_Form()
    return render_template("home.html", products = products)


@app.route("/dashboard")
def Dashboard():
    product_table = join_table()
    khata_member_table = khata_table()
    sales_average = sale_average()
    sale_grid = sales_table()
    category_count = category()
    product_count = product_counting()
    total_price = total_pricing()
    bar_graph()
    return render_template("dashboard.html", table = product_table, khata = khata_member_table, average = sales_average,
                           sales_grid = sale_grid, Category = category_count, product_count = product_count, total_price=total_price)
    
@app.route('/search', methods =["POST"])
def search():
    product = request.form.get("product")
    khata = request.form.get("khata")
    product_table =join_table()
    khata_member_table = khata_table()
    sales_average = sale_average()
    sale_grid = sales_table()
    category_count = category()
    product_count = product_counting()
    total_price = total_pricing()
    if product:
        result = search_product(product)
        return render_template("dashboard.html", table = result, khata = khata_member_table, average = sales_average,
                        sales_grid = sale_grid, Category = category_count, product_count = product_count, total_price=total_price)
    elif khata:
        result=search_khata(khata)
        return render_template("dashboard.html", table = product_table, khata = result, average = sales_average,
                        sales_grid = sale_grid, Category = category_count, product_count = product_count, total_price=total_price)
    else:
        return render_template("dashboard.html", table = product_table, khata = khata_member_table, average = sales_average,
                               sales_grid = sale_grid, Category = category_count, product_count = product_count, total_price=total_price)

@app.route('/productmanagement')
def productmanagement():
    products = product_Form()
    return render_template("product_management.html", products = products)
    
@app.route("/productadd", methods = ["POST"])
def product_addition():
    id = int(request.form.get("id"))
    name = request.form.get("name")
    category = request.form.get("cat")
    price = int(request.form.get("price"))
    add_product_in_db(id, name, category, price)
    products = product_Form()
    return render_template("product_management.html", products = products)

@app.route("/quantity", methods = ["POST"])
def quantity_add():
    id = int(request.form.get("product_id"))
    quantity = int(request.form.get("quantity"))
    add_quantity_in_db(id, quantity)
    products = product_Form()
    return render_template("product_management.html", products = products)

@app.route('/delproduct', methods=["POST"])
def delproduct_fun():
    product_id = int(request.form.get("product_id"))
    del_prod(product_id)
    products = product_Form()
    return render_template("product_management.html", products = products)

@app.route("/khatamanagement")
def khatamanagement():
    members = khata_members()
    return render_template("khata_management.html", khata_members = members)

@app.route("/khatapayment", methods =["POST"])
def khatapayment():
    name = request.form.get("member_name")
    price = int(request.form.get("price"))
    khata_payment(name, price)

    members = khata_members()
    return render_template("khata_management.html", khata_members = members)

@app.route("/delkhata", methods = ["POST"])
def delkhata():
    name = request.form.get("khataname")
    khatadel(name)
    members = khata_members()
    return render_template("khata_management.html", khata_members = members)

@app.route('/addkhata', methods = ["POST"])
def addkhata():
    name = request.form.get("name")
    khata_addition(name)
    members = khata_members()
    return render_template("khata_management.html", khata_members = members)
app.run(debug=True)


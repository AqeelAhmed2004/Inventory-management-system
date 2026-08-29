from flask import Flask, render_template, request, session
import mysql.connector
import os
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import webbrowser
from threading import Timer


def resource_path(relative_path):
    try:
        base_path  = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)



app = Flask(
                __name__,
                template_folder=resource_path("templates"),
                static_folder=resource_path("static")
            )

os.makedirs(resource_path(os.path.join("static", "images", "graphs")), exist_ok=True)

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
    curser.execute("""select product.product_id, product.product_name, product.product_category, product.product_purchase_price,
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
def sales_update(sale):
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
    plt.savefig(resource_path(os.path.join("static", "images", "graphs", "image1.png")))
    plt.close()

def sale_Average_graph():
    month_sale_table = monthsaletable()
    print(month_sale_table)
    month =[0]
    average = [0]
    for sale in month_sale_table:
        month.append(sale[0])
        average.append(int(sale[1]))
    plt.bar(month, average, color  = "purple", width=0.2)
    plt.xlabel("Months")
    plt.ylabel("Sales Average")
    plt.savefig(resource_path(os.path.join("static", "images", "graphs", "image2.png")))
    plt.close()
    
    

def add_product_in_db(id, name, category, price, purchase_price):
    query = "insert into product values (%s, %s, %s, %s, %s);"
    curser.execute(query, (id, name, category, price, purchase_price))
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
    db.commit()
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
    db.commit()
    
def monthsale():
    query = """select month(sale_date), avg(sales) from sales
               where month(sale_date) = month(curdate()) and sales != 0
               group by month(sale_date);"""
    curser.execute(query)
    result = curser.fetchone()
    return result

def monthprofit():
    query = """
        SELECT AVG(profit)
        FROM profit
        WHERE YEAR(profit_date) = YEAR(CURDATE())
          AND MONTH(profit_date) = MONTH(CURDATE());
    """
    curser.execute(query)
    result = curser.fetchone()
    return result[0]

def monthprofittable():
    query = """
                SELECT MONTH(profit_date), AVG(profit)
                FROM profit
                WHERE YEAR(profit_date) = YEAR(CURDATE())
                GROUP BY MONTH(profit_date)
                ORDER BY MONTH(profit_date) ASC;
            """
    curser.execute(query)
    result = curser.fetchall()
    return result
def monthsaletable():
    query = """
                SELECT MONTH(sale_date), AVG(sales)
                FROM sales
                WHERE YEAR(sale_date) = YEAR(CURDATE()) and sales != 0
                GROUP BY MONTH(sale_date)
                ORDER BY MONTH(sale_date) ASC;
            """
    curser.execute(query)
    result = curser.fetchall()
    return result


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
    bill_profit_percentage = 100 - ((total_purchasing_amount/total_bill_price)*100)
    session["total_profit"] = total_profit

    return render_template("bill.html", table = Bill_table, total_bill = total_bill_price, total_profit = total_profit, khata_name = khata_name,
                           bill_per = int(bill_profit_percentage))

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
    profit = session.get("total_profit")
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
    profit = session.get("total_profit")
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
    current_month_sale = monthsale()
    current_month_profit = monthprofit()
    month_profit_table = monthprofittable()
    month_sale_table = monthsaletable()
    sale_Average_graph()
    return render_template("dashboard.html", table = product_table, khata = khata_member_table, average = sales_average,
                           sales_grid = sale_grid, Category = category_count, product_count = product_count, total_price=total_price,
                           month_profit = current_month_profit, month_sale = current_month_sale, current_sale = current_month_sale,
                           current_profit = current_month_profit, profit_table = month_profit_table, sale_table = month_sale_table)
    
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
    current_month_sale = monthsale()
    current_month_profit = monthprofit()
    month_profit_table = monthprofittable()
    month_sale_table = monthsaletable()
    if product:
        result = search_product(product)
        return render_template("dashboard.html", table = result, khata = khata_member_table, average = sales_average,
                           sales_grid = sale_grid, Category = category_count, product_count = product_count, total_price=total_price,
                           month_profit = current_month_profit, month_sale = current_month_sale, current_sale = current_month_sale,
                           current_profit = current_month_profit, profit_table = month_profit_table, sale_table = month_sale_table)
    elif khata:
        result=search_khata(khata)
        return render_template("dashboard.html", table = product_table, khata = result, average = sales_average,
                           sales_grid = sale_grid, Category = category_count, product_count = product_count, total_price=total_price,
                           month_profit = current_month_profit, month_sale = current_month_sale, current_sale = current_month_sale,
                           current_profit = current_month_profit, profit_table = month_profit_table, sale_table = month_sale_table)
    else:
        return render_template("dashboard.html", table = product_table, khata = khata_member_table, average = sales_average,
                           sales_grid = sale_grid, Category = category_count, product_count = product_count, total_price=total_price,
                           month_profit = current_month_profit, month_sale = current_month_sale, current_sale = current_month_sale,
                           current_profit = current_month_profit, profit_table = month_profit_table, sale_table = month_sale_table)

@app.route('/productmanagement')
def productmanagement():
    products = product_Form()
    return render_template("product_management.html", products = products)
    
@app.route("/productadd", methods = ["POST"])
def product_addition():
    id = int(request.form.get("id"))
    name = request.form.get("name")
    category = request.form.get("cat")
    purchase_price = request.form.get("pur")
    price = int(request.form.get("price"))
    add_product_in_db(id, name, category, price, purchase_price)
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
def open_browser():
    webbrowser.open("http://127.0.0.1:5000")


if __name__ == "__main__":
    Timer(1, open_browser).start()
    app.run(host="127.0.0.1", port=5000, debug=False)

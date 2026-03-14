from flask import Flask, render_template, request
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client["project"]
table = db["Item"]
product=db["products"]
@app.route("/")
def home():
    return render_template("welcome.html")

@app.route("/register")
def register():
    return render_template("home.html")

@app.route("/success", methods=["GET","POST"])
def submit():

    fname = request.form["fname"]
    email = request.form["email"]
    password = request.form["password"]

    data = {
        "fname": fname,
        "email": email,
        "password": password,
    }

    table.insert_one(data)

    return render_template("success.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        fname = request.form["fname"]
        password = request.form["password"]

        user = table.find_one({"fname": {"$eq": fname}, "password": {"$eq": password}})

        if user:
            return render_template("success.html")

        return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        p_name = request.form["product"]
        p_id = request.form["product_id"]
        p_price = request.form["price"]

        data = {
            "p_name": p_name,
            "p_id": p_id,
            "p_price": p_price,
        }

        product.insert_one(data)
        return render_template("add.html", msg="Product added successfully!")

    return render_template("add.html")
@app.route("/view")
def view():
    products=product.find()
    return render_template("view.html", product=products)
@app.route("/edit",methods=["GET","POST"])
def edit():
    if request.method=="POST":
        p_name=request.form["p_name"]
        p_id=request.form["p_id"]
        p_price=request.form["p_price"]

        data={
            "p_name":p_name,
            "p_id":p_id,
            "p_price":p_price
        }
        product.update_one({"p_id":p_id},{"$set":data})
        return render_template("edit.html",msg="Product updated successfully!")
    else:
        p_id = request.args.get("p_id")
        if p_id:
            prod = product.find_one({"p_id": p_id})
            if prod:
                product_data = {
                    "name": prod["p_name"],
                    "id": prod["p_id"],
                    "price": prod["p_price"]
                }
                return render_template("edit.html", product=product_data)
        return render_template("edit.html", product=None)

if __name__ == "__main__":
    app.run(debug=True)

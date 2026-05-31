from flask import Flask, render_template, request, session, redirect, jsonify
from datetime import datetime

app = Flask(__name__)
app.secret_key = "cafe_retro_secret_key_2026"

# USERS (temporary DB)
users = {
    "admin": "1234"
}

# MENU (luxury coffee selection)
menu = [
    {
        "name": "Espresso",
        "price": 180,
        "description": "Intense single shot of expertly pulled espresso.",
        "image": "https://images.unsplash.com/photo-1511920170033-f8396924c348?auto=format&fit=crop&w=1600&q=80"
    },
    {
        "name": "Americano",
        "price": 220,
        "description": "Espresso diluted with hot water for a smooth finish.",
        "image": "https://tse3.mm.bing.net/th/id/OIP.vgtRBe4oZ_WvQv6jU_EW3QHaFE?pid=Api&P=0&h=180"
    },
    {
        "name": "Cappuccino",
        "price": 280,
        "description": "Velvety milk foam over a rich espresso base, finished with cocoa.",
        "image": "https://tse2.mm.bing.net/th/id/OIP.tsuo28RWH5EcxN5hhDpwaQHaE8?pid=Api&P=0&h=180"
    },
    {
        "name": "Mocha",
        "price": 360,
        "description": "Espresso, steamed milk and premium dark chocolate — a decadent treat.",
        "image": "https://tse1.mm.bing.net/th/id/OIP.s20TYngrUV73vCRPPCh4zQHaF6?pid=Api&P=0&h=180"
    }
]

# HOME
@app.route("/")
def home():
    if "user" not in session:
        return redirect("/login")
    return render_template("index.html", menu=menu, user=session.get("user"))

# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        if u in users and users[u] == p:
            session["user"] = u
            return redirect("/")
        return "Invalid credentials"

    return render_template("login.html")

# REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        if u in users:
            return "User already exists"

        users[u] = p
        return redirect("/login")

    return render_template("register.html")

# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

# CHECKOUT API
@app.route("/checkout", methods=["POST"])
def checkout():
    if "user" not in session:
        return jsonify({"redirect": "/login"})

    data = request.get_json()
    cart = data.get("cart", [])

    if not cart:
        return jsonify({"error": "Cart empty"}), 400

    total = sum(i["price"] * i["qty"] for i in cart)

    session["order"] = {
        "user": session["user"],
        "items": cart,
        "total": total,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    return jsonify({"redirect": "/checkout_page"})

# CHECKOUT PAGE
@app.route("/checkout_page")
def checkout_page():
    if "user" not in session:
        return redirect("/login")

    return render_template("checkout.html")

# RECEIPT
@app.route("/receipt")
def receipt():
    if "user" not in session:
        return redirect("/login")

    order = session.get("order")
    session.pop("order", None)

    return render_template("receipt.html", order=order)

if __name__ == "__main__":
    app.run(debug=True)
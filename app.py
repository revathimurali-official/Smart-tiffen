from flask import Flask, render_template, request

app = Flask(__name__)

menu = [
    {"item": "Idly (4 pcs) + Sambar", "price": 30, "cat": "Breakfast", "veg": "Veg"},
    {"item": "Dosa + Chutney", "price": 40, "cat": "Breakfast", "veg": "Veg"},
    {"item": "Pongal + Vada", "price": 50, "cat": "Breakfast", "veg": "Veg"},
    {"item": "Poori Masala", "price": 45, "cat": "Breakfast", "veg": "Veg"},
    {"item": "Upma + Kesari", "price": 35, "cat": "Breakfast", "veg": "Veg"},
    {"item": "Idiyappam (3 pcs)", "price": 40, "cat": "Breakfast", "veg": "Veg"},
    {"item": "Full Meals", "price": 90, "cat": "Lunch", "veg": "Veg"},
    {"item": "Chicken Biryani", "price": 130, "cat": "Lunch", "veg": "Non-Veg"},
    {"item": "Mutton Biryani", "price": 180, "cat": "Lunch", "veg": "Non-Veg"},
    {"item": "Curd Rice + Fry", "price": 60, "cat": "Lunch", "veg": "Veg"},
    {"item": "Lemon Rice + Appalam", "price": 55, "cat": "Lunch", "veg": "Veg"},
    {"item": "Fried Rice + Manchurian", "price": 100, "cat": "Lunch", "veg": "Veg"},
    {"item": "Chicken Fried Rice", "price": 120, "cat": "Lunch", "veg": "Non-Veg"},
    {"item": "Veg Thali", "price": 80, "cat": "Lunch", "veg": "Veg"},
    {"item": "Parotta (3 pcs) + Salna", "price": 60, "cat": "Dinner", "veg": "Veg"},
    {"item": "Chapathi (3 pcs)", "price": 45, "cat": "Dinner", "veg": "Veg"},
    {"item": "Chicken 65 + Parotta", "price": 140, "cat": "Dinner", "veg": "Non-Veg"},
    {"item": "Egg Dosa", "price": 50, "cat": "Dinner", "veg": "Non-Veg"},
    {"item": "Kothu Parotta", "price": 80, "cat": "Dinner", "veg": "Veg"},
    {"item": "Noodles Veg", "price": 70, "cat": "Dinner", "veg": "Veg"},
    {"item": "Filter Coffee", "price": 20, "cat": "Snacks", "veg": "Veg"},
    {"item": "Tea", "price": 15, "cat": "Snacks", "veg": "Veg"},
    {"item": "Vada (2 pcs)", "price": 25, "cat": "Snacks", "veg": "Veg"},
    {"item": "Bajji (2 pcs)", "price": 30, "cat": "Snacks", "veg": "Veg"},
]

tokens = [
    {"token": "T101", "name": "Revathi", "item": "Pongal + Vada", "cafe": "Anna Cafe", "time": "08:30 AM", "status": "Used"},
    {"token": "T102", "name": "Priya", "item": "Chicken Biryani", "cafe": "Amma Mess", "time": "12:30 PM", "status": "Used"},
    {"token": "T103", "name": "Kumar", "item": "Idly (4 pcs) + Sambar", "cafe": "Anna Cafe", "time": "08:45 AM", "status": "Pending"},
    {"token": "T104", "name": "Murugan", "item": "Full Meals", "cafe": "Amma Mess", "time": "01:00 PM", "status": "Pending"},
    {"token": "T105", "name": "Lakshmi", "item": "Filter Coffee", "cafe": "Anna Cafe", "time": "04:00 PM", "status": "Used"},
    {"token": "T106", "name": "Divya", "item": "Parotta (3 pcs) + Salna", "cafe": "Amma Mess", "time": "07:30 PM", "status": "Pending"},
    {"token": "T107", "name": "Arun", "item": "Chicken 65 + Parotta", "cafe": "Amma Mess", "time": "08:00 PM", "status": "Pending"},
    {"token": "T108", "name": "Sneha", "item": "Dosa + Chutney", "cafe": "Anna Cafe", "time": "09:00 AM", "status": "Used"},
]

fees = [
    {"name": "Revathi", "month": "Dec", "amount": 2500, "status": "Paid"},
    {"name": "Priya", "month": "Dec", "amount": 2500, "status": "Pending"},
    {"name": "Kumar", "month": "Dec", "amount": 2500, "status": "Paid"},
    {"name": "Murugan", "month": "Dec", "amount": 2500, "status": "Pending"},
]

@app.route("/")
def home():
    total_tokens = len(tokens)
    used = len([t for t in tokens if t["status"] == "Used"])
    pending_fees = sum(f["amount"] for f in fees if f["status"] == "Pending")
    price_map = {m["item"]: m["price"] for m in menu}
    total_sales = sum(price_map.get(t["item"], 0) for t in tokens)
    return render_template("index.html", menu=menu, tokens=tokens, fees=fees, total_tokens=total_tokens, used=used, pending_fees=pending_fees, total_sales=total_sales)

@app.route("/book", methods=["GET", "POST"])
def book():
    if request.method == "POST":
        name = request.form.get("name")
        item = request.form.get("item")
        cafe = request.form.get("cafe")
        new_token = "T" + str(100 + len(tokens) + 1)
        tokens.append({"token": new_token, "name": name, "item": item, "cafe": cafe, "time": "Now", "status": "Pending"})
        return render_template("book.html", menu=menu, success=True, token=new_token, name=name, item=item)
    return render_template("book.html", menu=menu)

if __name__ == "__main__":
    app.run(debug=True)

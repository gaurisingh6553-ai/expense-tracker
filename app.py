from flask import Flask, render_template_string, request, redirect
from pymongo import MongoClient
from bson.objectid import ObjectId
from datetime import date

app = Flask(__name__)

# PASTE YOUR MONGODB LINK HERE
MONGO_URI = "mongodb+srv://gaurisingh6553_db_user:UrO4dS3PPOjAGdXL@cluster0.un3psjq.mongodb.net/"

client = MongoClient(MONGO_URI)
db = client["expenseDB"]
collection = db["expenses"]

HTML = """
<!DOCTYPE html>
<html>
<head>
<style>
body { font-family: Arial; background: #ffeef5; text-align: center; }
.box { background: white; width: 420px; margin: 30px auto; padding: 20px; border-radius: 20px; box-shadow: 0 0 20px #ffb3d1; }
input, select { padding: 10px; margin: 5px; border-radius: 10px; border: 1px solid #ddd; width: 90%; }
button { background: #ff4d8d; color: white; border: none; padding: 10px 20px; border-radius: 10px; cursor: pointer; font-weight: bold; }
.item { display: flex; justify-content: space-between; align-items: center; background: #fff0f6; padding: 10px; margin: 8px 0; border-radius: 10px; text-align: left; }
.del { color: red; text-decoration: none; font-weight: bold; font-size: 18px; }
.total { font-size: 22px; color: #ff4d8d; font-weight: bold; }
.small { font-size: 12px; color: #888; }
</style>
</head>
<body>
<div class="box">
<h2>My Expense Tracker</h2>
<form method="POST" action="/add">
  <input name="item" placeholder="What did you spend on? ex: Tea" required><br>
  <input name="price" type="number" placeholder="Amount in Rs?" required><br>
  <input name="date" type="date" value="{{ today }}" required><br>
  <select name="category">
    <option>Food</option>
    <option>Shopping</option>
    <option>Travel</option>
    <option>Study</option>
    <option>Other</option>
  </select><br><br>
  <button>Add Expense</button>
</form>
<hr>
{% for e in data %}
<div class="item">
  <div>
    <b>{{ e.category }} - {{ e.item }}</b><br>
    <span class="small">{{ e.date }}</span>
  </div>
  <div>Rs. {{ e.price }} <a class="del" href="/delete/{{ e._id }}">X</a></div>
</div>
{% endfor %}
<hr>
<div class="total">Total Spent: Rs. {{ total }}</div>
</div>
</body>
</html>
"""

@app.route("/")
def home():
    data = list(collection.find().sort("_id", -1))
    total = sum(int(e.get("price", 0)) for e in data)
    today = date.today().isoformat()
    return render_template_string(HTML, data=data, total=total, today=today)

@app.route("/add", methods=["POST"])
def add():
    collection.insert_one({"item": request.form["item"], "price": request.form["price"], "category": request.form["category"], "date": request.form["date"]})
    return redirect("/")

@app.route("/delete/<id>")
def delete(id):
    collection.delete_one({"_id": ObjectId(id)})
    return redirect("/")

import os
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)


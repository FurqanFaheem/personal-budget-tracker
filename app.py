from flask import Flask, render_template, request, redirect
from database import init_db, add_transaction, get_all_transactions

app = Flask(__name__)
init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        entry_type = request.form["type"]
        amount = float(request.form["amount"])
        description = request.form["description"]
        date = request.form["date"]
        add_transaction(entry_type, amount, description, date)
        return redirect("/")

    transactions = get_all_transactions()
    return render_template("index.html", transactions=transactions)

if __name__ == "__main__":
    app.run(debug=True)

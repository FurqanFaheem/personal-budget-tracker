from flask import Flask, render_template, request, redirect, url_for
from database import init_db, add_transaction, get_all_transactions, delete_transaction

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

@app.post("/delete/<int:txn_id>")
def delete(txn_id: int):
    try:
        delete_transaction(txn_id)
    finally:
        return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)

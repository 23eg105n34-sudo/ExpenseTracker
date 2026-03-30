from flask import Flask, render_template, request

app = Flask(__name__)

expenses = []
budget = 5000


@app.route("/", methods=["GET", "POST"])
def dashboard():

    global expenses

    if request.method == "POST":

        amount = float(request.form["amount"])

        expenses.append(amount)

    total = sum(expenses)

    count = len(expenses)

    avg = total / count if count > 0 else 0

    savings = budget - total

    percent = (savings / budget) * 100 if budget > 0 else 0

    return render_template(
        "dashboard.html",
        expenses=expenses,
        total=round(total, 2),
        avg=round(avg, 2),
        savings=round(savings, 2),
        percent=round(percent, 2),
    )


if __name__ == "__main__":
    app.run(debug=True)
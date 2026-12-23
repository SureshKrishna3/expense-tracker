from flask import Flask, request, jsonify
from datetime import datetime
from collections import defaultdict

app = Flask(__name__)

# Temporary storage: expenses will reset when the application restarts.
expenses = []


# Add Expense
@app.route("/add", methods=["POST"])
def add_expense():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Please send expense details as JSON"}), 400

    amount = data.get("amount")
    category = data.get("category")
    description = data.get("description", "")
    date = data.get("date", datetime.now().strftime("%Y-%m-%d"))

    if amount is None or not category:
        return jsonify({"error": "Amount and category are required"}), 400

    try:
        amount = float(amount)
    except (TypeError, ValueError):
        return jsonify({"error": "Amount must be a valid number"}), 400

    if amount <= 0:
        return jsonify({"error": "Amount must be greater than 0"}), 400

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except (TypeError, ValueError):
        return jsonify({"error": "Date must use YYYY-MM-DD format"}), 400

    expense = {
        "id": len(expenses) + 1,
        "amount": amount,
        "category": str(category),
        "description": str(description),
        "date": date
    }

    expenses.append(expense)

    return jsonify({
        "message": "Expense added successfully",
        "expense": expense
    }), 201


# List All Expenses
@app.route("/expenses", methods=["GET"])
def get_expenses():
    return jsonify({
        "count": len(expenses),
        "expenses": expenses
    })


# Calculate Total Expense
@app.route("/total", methods=["GET"])
def get_total():
    total = sum(expense["amount"] for expense in expenses)

    return jsonify({
        "total_expense": round(total, 2)
    })
# Delete Expense
@app.route("/delete/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)

            return jsonify({
                "message": "Expense deleted successfully"
            })

    return jsonify({
        "error": "Expense not found"
    }), 404


# Category-wise Summary
@app.route("/category-summary", methods=["GET"])
def category_summary():
    summary = defaultdict(float)

    for expense in expenses:
        summary[expense["category"]] += expense["amount"]

    result = {
        category: round(amount, 2)
        for category, amount in summary.items()
    }

    return jsonify(result)


# Monthly Summary
@app.route("/monthly-summary", methods=["GET"])
def monthly_summary():
    summary = defaultdict(float)

    for expense in expenses:
        month = expense["date"][:7]  # YYYY-MM
        summary[month] += expense["amount"]

    result = {
        month: round(amount, 2)
        for month, amount in summary.items()
    }

    return jsonify(result)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to Expense Tracker API",
        "available_routes": [
            "/add",
            "/expenses",
            "/total",
            "/category-summary",
            "/monthly-summary"
        ]
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

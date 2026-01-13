import pandas as pd

transactions = [
    # January
    {"id": 1, "amount": 5000, "type": "income", "category": "salary", "month": "Jan"},
    {"id": 2, "amount": 1500, "type": "expense", "category": "rent", "month": "Jan"},
    {"id": 3, "amount": 400, "type": "expense", "category": "food", "month": "Jan"},
    {
        "id": 4,
        "amount": 1200,
        "type": "income",
        "category": "investment",
        "month": "Jan",
    },
    # February
    {"id": 5, "amount": 5200, "type": "income", "category": "salary", "month": "Feb"},
    {"id": 6, "amount": 1500, "type": "expense", "category": "rent", "month": "Feb"},
    {"id": 7, "amount": 450, "type": "expense", "category": "food", "month": "Feb"},
    {"id": 8, "amount": 800, "type": "expense", "category": "travel", "month": "Feb"},
    # March
    {"id": 9, "amount": 5100, "type": "income", "category": "salary", "month": "Mar"},
    {"id": 10, "amount": 1500, "type": "expense", "category": "rent", "month": "Mar"},
    {"id": 11, "amount": 420, "type": "expense", "category": "food", "month": "Mar"},
    {
        "id": 12,
        "amount": 600,
        "type": "expense",
        "category": "insurance",
        "month": "Mar",
    },
]

incomes = [t for t in transactions if t["type"] == "income"]
expenses = [t for t in transactions if t["type"] == "expense"]

amounts_signed = [
    t["amount"] if t["type"] == "income" else -t["amount"] for t in transactions
]

transactions_taged = [
    {
        **t,
        "tag": "high" if t["amount"] > 1000 else "low",
        "signed_amount": t["amount"] if t["type"] == "income" else -t["amount"],
    }
    for t in transactions
]

month_sum = {
    month: sum(t["signed_amount"] for t in transactions_taged if t["month"] == month)
    for month in set(t["month"] for t in transactions_taged)
}

print(month_sum)

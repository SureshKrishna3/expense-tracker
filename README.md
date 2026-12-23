# Expense Tracker API

A beginner-friendly Flask mini-project based on the Mini Project + Git + Docker Practical Guide.

## Features

- Add an expense
- List all expenses
- Calculate total expenses
- View category-wise summary
- View monthly summary

## Run locally on Windows

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/add` | Add an expense |
| GET | `/expenses` | List all expenses |
| GET | `/total` | Calculate total expenses |
| GET | `/category-summary` | Category-wise summary |
| GET | `/monthly-summary` | Monthly summary |

### Example request for POST /add

Send this JSON body using Postman or another API client:

```json
{
  "amount": 150,
  "category": "Food",
  "description": "Lunch",
  "date": "2026-12-23"
}
```

The `date` field is optional. If omitted, today's date is used.

## Important note

This starter version stores expenses in a Python list. Data is temporary and resets when the application restarts. Database storage can be added later as an enhancement.

## Docker

```powershell
docker build -t expense-tracker:v1 .
docker run -d --name expense-tracker -p 5000:5000 expense-tracker:v1
```

Open http://localhost:5000

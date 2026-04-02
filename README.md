# 💰 Finance Tracker Backend (FastAPI)

---

# 📌 Project Overview

This project is a **Python-based Finance Tracking Backend System** built using **FastAPI, SQLAlchemy, and SQLite**.

It allows users to:

* Manage financial transactions (income & expenses)
* Perform full CRUD operations
* Filter transactions using multiple conditions
* Generate financial summaries and analytics
* Handle role-based access (Admin, Analyst, Viewer)

This backend is designed to simulate a real-world finance dashboard system.

---

# 🏗️ Project Architecture

The application follows a **layered architecture**:

```
Client → API Routes → Business Logic → Database
```

### Layers Explanation:

* **Client Layer**

  * Swagger UI / Postman / Frontend
  * Sends HTTP requests

* **Routes Layer**

  * Handles API endpoints
  * Validates request and calls logic

* **Schemas Layer**

  * Ensures input validation using Pydantic

* **Models Layer**

  * Defines database structure

* **Database Layer**

  * SQLite + SQLAlchemy ORM

---

# 📁 Folder Structure (Detailed)

```
finance_tracker/
│
├── main.py                  # App entry point
├── requirements.txt         # Dependencies
│
├── database/
│   └── db.py                # DB connection setup
│
├── models/
│   ├── user_model.py        # User table
│   └── transaction_model.py # Transaction table
│
├── schemas/
│   └── transaction_schema.py # Validation schema
│
├── routes/
│   ├── user_routes.py
│   ├── transaction_routes.py
│   └── summary_routes.py
│
├── utils/
│   └── permissions.py       # Role-based logic
│
└── README.md
```

---

# 📄 File-by-File Explanation

### 🔹 main.py

* Entry point of application
* Initializes FastAPI
* Connects routes
* Creates database tables

---

### 🔹 database/db.py

* Configures SQLite database
* Creates engine and session
* Base class for models

---

### 🔹 models/user_model.py

Defines User table:

* id → Primary key
* name → User name
* email → Unique email
* password → User password
* role → viewer / analyst / admin

---

### 🔹 models/transaction_model.py

Defines Transaction table:

* id → Primary key
* amount → Transaction value
* type → income / expense
* category → e.g. food, rent
* date → Transaction date
* notes → Description

---

### 🔹 schemas/transaction_schema.py

* Validates incoming request
* Ensures:

  * Correct data types
  * Valid transaction type (income/expense)

---

### 🔹 utils/permissions.py

* Defines role-based permissions
* Controls access for APIs

---

### 🔹 routes/user_routes.py

Handles user operations:

* Create user
* View users

---

### 🔹 routes/transaction_routes.py

Handles all transaction logic:

* Create transaction
* View transactions
* Update transaction
* Delete transaction
* Filter transactions

---

### 🔹 routes/summary_routes.py

Handles analytics:

* Total income
* Total expense
* Balance
* Category-wise breakdown

---

# 🔄 API ENDPOINTS (DETAILED)

---

# 👤 USER APIs

## ➤ Create User

```
POST /users
```

### Definition:

Creates a new user with role.

### Input:

```json
{
  "name": "John",
  "email": "john@gmail.com",
  "password": "1234",
  "role": "admin"
}
```

---

## ➤ Get Users

```
GET /users
```

### Definition:

Fetch all users from database.

---

# 💰 TRANSACTION APIs

---

## ➤ Create Transaction

```
POST /transactions?role=admin
```

### Definition:

Creates a new financial record.

### Access:

Only **Admin**

### Input:

```json
{
  "amount": 5000,
  "type": "income",
  "category": "salary",
  "date": "2026-04-01",
  "notes": "Salary"
}
```

---

## ➤ Get Transactions

```
GET /transactions
```

### Definition:

Fetch all transactions.

---

## ➤ Filter Transactions

```
GET /transactions?type=expense&category=food&date=2026-04-01
```

### Definition:

Filters transactions based on:

* type
* category
* date

---

## ➤ Update Transaction

```
PUT /transactions/{id}?role=admin
```

### Definition:

Updates an existing transaction using ID.

### Purpose:

Modify existing data.

---

## ➤ Delete Transaction

```
DELETE /transactions/{id}?role=admin
```

### Definition:

Deletes a transaction by ID.

---

# 📊 SUMMARY API

---

## ➤ Get Summary

```
GET /summary
```

### Definition:

Provides financial insights.

### Output:

```json
{
  "total_income": 5000,
  "total_expense": 1000,
  "balance": 4000,
  "category_breakdown": {
    "salary": 5000,
    "food": 1000
  }
}
```

---

# 🔐 ROLE-BASED ACCESS

| Role    | Permissions   |
| ------- | ------------- |
| Viewer  | Read only     |
| Analyst | Read + filter |
| Admin   | Full access   |

---

# ❗ VALIDATION & ERROR HANDLING

### Validation:

* Transaction type must be:

  * income
  * expense

### Errors:

* 403 → Unauthorized access
* 404 → Data not found
* 422 → Invalid input

---

# ▶️ HOW TO RUN PROJECT

### Step 1: Navigate

```
cd finance_tracker
```

### Step 2: Install dependencies

```
pip install -r requirements.txt
```

### Step 3: Run server

```
uvicorn main:app --reload
```

### Step 4: Open API Docs

```
http://127.0.0.1:8000/docs
```

---

# 🧪 SAMPLE TEST FLOW

1. Create user (admin)
2. Add transactions
3. Fetch transactions
4. Apply filters
5. Update transaction
6. Delete transaction
7. View summary

---

# ⚙️ FEATURES IMPLEMENTED

✅ Full CRUD operations
✅ Filtering (type, category, date)
✅ Role-based access
✅ Summary analytics
✅ Validation & error handling
✅ Clean architecture

---

# 🧠 DESIGN DECISIONS

* **FastAPI** → Fast & modern API framework
* **SQLAlchemy** → ORM for DB operations
* **SQLite** → Lightweight DB
* **Modular Structure** → Easy scalability

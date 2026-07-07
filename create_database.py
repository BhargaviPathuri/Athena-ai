import sqlite3
import random

connection = sqlite3.connect("data/company.db")
cursor = connection.cursor()

# -----------------------------
# Employees
# -----------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS Employees(
    employee_id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INTEGER,
    city TEXT
)
""")

# -----------------------------
# Departments
# -----------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS Departments(
    department_id INTEGER PRIMARY KEY,
    department_name TEXT
)
""")

# -----------------------------
# Products
# -----------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS Products(
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    price INTEGER
)
""")

departments = [
    "Engineering",
    "Finance",
    "Marketing",
    "Sales",
    "HR",
    "Cloud",
    "Security"
]

cities = [
    "New York",
    "Dallas",
    "Seattle",
    "Austin",
    "Chicago",
    "San Jose"
]

names = [
    "John","Alice","David","Sophia","Chris",
    "Emily","Michael","Daniel","Olivia","Emma",
    "James","Robert","William","Ava","Noah",
    "Liam","Isabella","Mia","Charlotte","Lucas"
]

products = [
    "Laptop",
    "Keyboard",
    "Mouse",
    "Monitor",
    "SSD",
    "GPU",
    "CPU",
    "RAM",
    "Tablet",
    "Server"
]

# -----------------------------
# Insert Departments
# -----------------------------

for i, dept in enumerate(departments, start=1):

    cursor.execute(
        "INSERT OR IGNORE INTO Departments VALUES (?,?)",
        (i, dept)
    )

# -----------------------------
# Insert Employees
# -----------------------------

for i in range(1,301):

    cursor.execute(
        "INSERT OR REPLACE INTO Employees VALUES (?,?,?,?,?)",
        (
            i,
            random.choice(names),
            random.choice(departments),
            random.randint(50000,180000),
            random.choice(cities)
        )
    )

# -----------------------------
# Insert Products
# -----------------------------

for i in range(1,51):

    cursor.execute(
        "INSERT OR REPLACE INTO Products VALUES (?,?,?)",
        (
            i,
            random.choice(products),
            random.randint(20,4000)
        )
    )

connection.commit()
connection.close()

print("✅ Company Database Created Successfully!")
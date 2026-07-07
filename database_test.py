from athena.database import generate_sql
from athena.database import explain_sql
from athena.database import optimize_query

print("=" * 50)
print("SQL Generator")
print("=" * 50)

print(generate_sql(
    "Show all employees hired after January 2024"
))

print("\n" + "=" * 50)
print("SQL Explainer")
print("=" * 50)

print(explain_sql(
    "SELECT * FROM employees;"
))

print("\n" + "=" * 50)
print("SQL Optimizer")
print("=" * 50)

print(optimize_query(
    "SELECT * FROM employees;"
))
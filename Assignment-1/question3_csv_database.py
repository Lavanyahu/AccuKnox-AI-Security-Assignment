

import csv
import sqlite3
from pathlib import Path

# 1. Define file paths
csv_file = Path(__file__).with_name("users.csv")
db_file = Path(__file__).with_name("users.db")

# 2. Read data from CSV
users = []

with open(csv_file, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["name"].strip()
        email = row["email"].strip()

        if name and email:
            users.append((name, email))

# 3. Connect to SQLite database
connection = sqlite3.connect(db_file)
cursor = connection.cursor()

# 4. Create users table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE
    )
""")

# 5. Insert CSV records into database
inserted_count = 0

for name, email in users:
    cursor.execute(
        "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
        (name, email)
    )
    inserted_count += cursor.rowcount

connection.commit()

# 6. Retrieve and display stored records
cursor.execute("SELECT id, name, email FROM users")
records = cursor.fetchall()

print("Users successfully imported into SQLite database!")
print("\nUsers stored in database:\n")

for record in records:
    print("ID:", record[0])
    print("Name:", record[1])
    print("Email:", record[2])
    print("-" * 40)

print("Total records inserted:", inserted_count)
print("Total users stored:", len(records))

# 7. Close database connection
connection.close()

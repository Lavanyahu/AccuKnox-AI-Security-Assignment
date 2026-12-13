
import requests
import sqlite3

# 1. API configuration
API_URL = "https://openlibrary.org/search.json"

params = {
    "q": "python programming",
    "limit": 10
}

# 2. Fetch data from the API
try:
    response = requests.get(API_URL, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()
    books = data.get("docs", [])

    print("Successfully retrieved book data.")

except requests.exceptions.RequestException as error:
    print("API request failed:", error)
    raise SystemExit(1)

except ValueError:
    print("Invalid JSON response received.")
    raise SystemExit(1)


# 3. Connect to SQLite database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

# 4. Create the books table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        publication_year INTEGER,
        UNIQUE(title, author, publication_year)
    )
""")

# 5. Insert book records
for book in books:
    title = book.get("title", "Unknown title")

    authors = book.get("author_name", [])
    author = authors[0] if authors else "Unknown author"

    year = book.get("first_publish_year")

    cursor.execute("""
        INSERT OR IGNORE INTO books
        (title, author, publication_year)
        VALUES (?, ?, ?)
    """, (title, author, year))

connection.commit()

# 6. Retrieve books from database
cursor.execute("""
    SELECT title, author, publication_year
    FROM books
""")

stored_books = cursor.fetchall()

# 7. Display the results
print("\nBooks stored in SQLite database:\n")

for title, author, year in stored_books:
    print("Title:", title)
    print("Author:", author)
    print("Publication Year:", year)
    print("-" * 40)

print("Total books stored:", len(stored_books))

# 8. Close database connection
connection.close()

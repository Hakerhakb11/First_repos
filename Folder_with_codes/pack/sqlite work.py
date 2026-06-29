import sqlite3

DB_NAME = "sqlite_db.db"

# with sqlite3.connect(DB_NAME) as sqlite_conn:
#     sql_request = "SELECT * FROM courses"
#     sql_cursor = sqlite_conn.execute(sql_request)
#     # for record in sql_cursor:
#     #     print(record)
#     records = sql_cursor.fetchall()
#     print(records)
# courses = [
#     (2, "Java course", 99, 30),
#     (3, "C++ course", 98, 35),
#     (4, "C course", 94, 36)
# ]

# with sqlite3.connect(DB_NAME) as sqlite_conn:
#     sql_request = "INSERT INTO courses VALUES (?, ?, ?, ?)"
#     for course in courses:
#         sqlite_conn.execute(sql_request, course)
#     sqlite_conn.commit()

# with sqlite3.connect(DB_NAME) as sqlite_conn:
#     print(sqlite_conn)
#     print(sqlite3.version)

# Create new table
# with sqlite3.connect(DB_NAME) as sqlite_conn:
#     sql_request = """CREATE TABLE IF NOT EXISTS courses(
#     id integer PRIMARY KEY,
#     title text NOT NULL,
#     students_qty integer,
#     reviews_qty integer
#     );"""
#     sqlite_conn.execute(sql_request)

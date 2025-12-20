import sqlite3

# connect to your existing database
conn = sqlite3.connect('data.db')
cursor = conn.cursor()

# Fetch everything from user table
cursor.execute("SELECT * FROM user")
rows = cursor.fetchall()

# Display the rows
if rows:
    print("All users in 'user' table:")
    for row in rows:
        print(row)
else:
    print("No users found in the table.")

conn.close()

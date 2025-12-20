import sqlite3

conn = sqlite3.connect('data.db')

cursor = conn.cursor()

quary = (''' CREATE TABLE IF NOT EXISTS user(
     ID INTEGER PRIMARY KEY,
     NAME TEXT,
     email TEXT,
     password TEXT
);
''')
conn.execute(quary)



#multi line input and insert multi
n = input("enter your name:")
e = input("enter your email:")
p =input("enter your password:") 

ins = "INSERT INTO user(name,email,password) VALUES (?,?,?)"

cursor.execute(ins, (n,e,p, ))
conn.commit()

cursor.execute("SELECT * FROM user")
rows = cursor.fetchall()
for row in rows:
    print(row)

conn.commit()
conn.close()

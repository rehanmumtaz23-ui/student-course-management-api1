import sqlite3

conn=sqlite3.connect("database.db")
cursor=conn.cursor()

#This is the student table

cursor.execute("""CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                      name Text NOT NULL)""")

#This is the course table

cursor.execute("""CREATE TABLE IF NOT EXISTS courses(id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                    title TEXT NOT NULL)""")

#This is the enrollement table

cursor.execute("""CREATE TABLE IF NOT EXISTS enrollemnts(id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                         student_id INTEGER,
                                                         course_id INTEGER,
                                                         FOREIGN KEY(student_id)REFERENCES students(id),
                                                         FOREIGN KEY(course_id)REFERENCES courses(id))""")

conn.commit()
conn.close()
print("Database Created Successfully")


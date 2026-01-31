from flask import Flask,request,jsonify
import sqlite3

app=Flask(__name__)

def get_db_connection():
    conn=sqlite3.connect("database.db")
    conn.row_factory=sqlite3.Row
    return conn

@app.route("/")
def home():
    return jsonify({"message":"Student app management api running"})

@app.route("/api/students",methods=["GET","POST"])
def get_students():
    conn=get_db_connection()
    cursor=conn.cursor()
    
    if request.method=="POST":
        data=request.get_json()
        
        cursor.execute("INSERT INTO students(name)VALUES(?)",(data["name"],))
        conn.commit()
        conn.close()
        return jsonify({"message":"Student added successfully"}),201
    
    
    if request.method=="GET":
       cursor.execute("SELECT * FROM students")
       rows=cursor.fetchall()
       students=[]
       for row in rows:
        students.append({
            "id":row["id"],
            "name":row["name"]
        })
    
    conn.close()
    return jsonify(students)



    
    
    
    

if __name__=="__main__":
    app.run(debug=True)
    
    
    
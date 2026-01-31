from flask import Flask,request,jsonify
import sqlite3

def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn


app=Flask(__name__)

def get_db_connection():
    conn=sqlite3.connect("database.db")
    conn.row_factory=sqlite3.Row
    return conn


@app.route("/")
def home():
    return jsonify({"message":"Student app management api running"})



@app.route("/api/students",methods=["GET","POST"])
def students():
    conn=get_db_connection()
    cursor=conn.cursor()
    
    if request.method=="POST":
        data=request.get_json()
        
        
        if not data or "name" not in data or not data["name"].strip():
            return jsonify({"error": "Name is required"}), 400
        
        cursor.execute("INSERT INTO students(name)VALUES(?)",(data["name"],))
        conn.commit()
        conn.close()
        return jsonify({"message":"Student added successfully"}),201
       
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


@app.route("/api/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json()

    if not data or "name" not in data or not data["name"].strip():
        return jsonify({"error": "Name is required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE students SET name = ? WHERE id = ?",
        (data["name"], student_id)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Student updated successfully"}), 200



@app.route("/api/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Student deleted successfully"}), 200


@app.route("/api/courses",methods=["GET","POST"])
def courses():
    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        data = request.get_json()

        if not data or "title" not in data or not data["title"].strip():
            return jsonify({"error": "Course title is required"}), 400

        cursor.execute(
            "INSERT INTO courses (title) VALUES (?)",
            (data["title"],)
        )
        conn.commit()
        conn.close()
        return jsonify({"message": "Course Added Successfully"}), 201

    cursor.execute("SELECT * FROM courses")
    rows = cursor.fetchall()
    conn.close()

    return jsonify([dict(row) for row in rows])


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    data = request.get_json()

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE courses SET title = ? WHERE id = ?",
        (data["title"], course_id)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Course updated successfully"}), 200


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM courses WHERE id = ?", (course_id,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Course deleted successfully"}), 200

    
    
    


@app.route("/api/enrollment", methods=["POST"])
def enroll_student():
    data = request.get_json()

    if not data or "student_id" not in data or "course_id" not in data:
        return jsonify({"error": "student_id and course_id are required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()


    cursor.execute("SELECT * FROM students WHERE id = ?", (data["student_id"],))
    student = cursor.fetchone()
    if not student:
        conn.close()
        return jsonify({"error": "Student not found"}), 404

    
    cursor.execute("SELECT * FROM courses WHERE id = ?", (data["course_id"],))
    course = cursor.fetchone()
    if not course:
        conn.close()
        return jsonify({"error": "Course not found"}), 404

    cursor.execute(
        "SELECT * FROM enrollments WHERE student_id = ? AND course_id = ?",
        (data["student_id"], data["course_id"])
    )
    if cursor.fetchone():
        conn.close()
        return jsonify({"error": "Student already enrolled in this course"}), 400

    
    cursor.execute(
        "INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)",
        (data["student_id"], data["course_id"])
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Student enrolled successfully"}), 201


@app.route("/api/students/<int:student_id>/courses", methods=["GET"])
def student_courses(student_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT courses.id, courses.title
        FROM courses
        JOIN enrollments ON courses.id = enrollments.course_id
        WHERE enrollments.student_id = ?
    """, (student_id,))

    rows = cursor.fetchall()
    conn.close()

    return jsonify([dict(row) for row in rows])

  
    

if __name__=="__main__":
    app.run(debug=True)
    
    
    
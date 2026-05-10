from flask import Flask, render_template, request

app = Flask(__name__)

# -------------------------
# STORE ALLOCATION HISTORY
# -------------------------
allocation_history = []

# -------------------------
# RESOURCE DATA
# -------------------------
classrooms = [
    {"name": "A101", "capacity": 40, "faculty": "Mr. Manoj"},
    {"name": "A102", "capacity": 40, "faculty": "Dr. Kavitha"},
    {"name": "A103", "capacity": 60, "faculty": "Mr. Arun"},
    {"name": "A104", "capacity": 80, "faculty": "Dr. Suresh"},
    {"name": "A105", "capacity": 50, "faculty": "Ms. Anitha"},
    {"name": "A106", "capacity": 70, "faculty": "Mr. Rahul"},
    {"name": "B201", "capacity": 60, "faculty": "Dr. Priya"},
    {"name": "B202", "capacity": 80, "faculty": "Mr. Ramesh"}
]

labs = [
    {"name": "Computer Lab 1", "capacity": 30},
    {"name": "Computer Lab 2", "capacity": 40},
    {"name": "Programming Lab", "capacity": 50}
]

exam_halls = [
    {"name": "Exam Hall 1", "capacity": 120},
    {"name": "Exam Hall 2", "capacity": 150}
]

faculty = [
    "Mr. Manoj","Dr. Kavitha","Mr. Arun","Dr. Suresh",
    "Ms. Anitha","Mr. Rahul","Dr. Priya","Mr. Ramesh"
]

# -------------------------
# HOME PAGE
# -------------------------
@app.route("/")
def home():
    return render_template("home.html")


# -------------------------
# DASHBOARD
# -------------------------
@app.route("/dashboard")
def dashboard():

    return render_template(
        "dashboard.html",
        classrooms=classrooms,
        labs=labs,
        exams=exam_halls,
        history=allocation_history
    )


# -------------------------
# RESOURCES PAGE
# -------------------------
@app.route("/resources")
def resources():

    used_rooms = [a["room"] for a in allocation_history]
    used_faculty = [a["faculty"] for a in allocation_history]

    return render_template(
        "resources.html",
        classrooms=classrooms,
        labs=labs,
        exams=exam_halls,
        faculty=faculty,
        used_rooms=used_rooms,
        used_faculty=used_faculty
    )


# -------------------------
# HISTORY PAGE
# -------------------------
@app.route("/allocation")
def allocation():

    return render_template(
        "history.html",
        history=allocation_history
    )


# -------------------------
# ALLOCATION LOGIC
# -------------------------
@app.route("/allocate", methods=["POST"])
def allocate():

    students = int(request.form["students"])
    resource = request.form["resource"]

    used_rooms = [a["room"] for a in allocation_history]

    room = None
    faculty_name = None


    if resource == "Classroom":

        for r in classrooms:

            if students <= r["capacity"] and r["name"] not in used_rooms:

                room = r["name"]
                faculty_name = r["faculty"]
                break


    elif resource == "Laboratory":

        for l in labs:

            if students <= l["capacity"] and l["name"] not in used_rooms:

                room = l["name"]
                faculty_name = "Lab Instructor"
                break


    elif resource == "Examination Hall":

        for e in exam_halls:

            if students <= e["capacity"] and e["name"] not in used_rooms:

                room = e["name"]
                faculty_name = "Exam Superintendent"
                break


    if room is None:

        room = "Emergency Hall"
        faculty_name = "Temporary Faculty"


    allocation = {
        "id": len(allocation_history) + 1,
        "students": students,
        "resource": resource,
        "room": room,
        "faculty": faculty_name
    }

    allocation_history.append(allocation)


    return render_template(
        "result.html",
        students=students,
        resource=resource,
        room=room,
        faculty=faculty_name
    )


# -------------------------
# RUN SERVER
# -------------------------
if __name__ == "__main__":
    app.run()
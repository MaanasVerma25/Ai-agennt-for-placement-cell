"""
============================================================
  College Placement Cell AI Chatbot
  Uses keyword matching + if-else logic on a static dataset
  No ML, no database, no API required
============================================================
"""

# ─────────────────────────────────────────────
#  STUDENT DATASET (10 dummy profiles)
# ─────────────────────────────────────────────
students = [
    {
        "id": "S001", "name": "Aarav Sharma", "branch": "Computer Science",
        "cgpa": 8.7, "attendance": 88, "backlogs": 0,
        "skills": ["Python", "Machine Learning", "Django", "SQL"],
        "projects": ["E-commerce Website", "Sentiment Analysis Tool"],
        "internships": ["Google Summer Intern (2024)"],
        "placed": True, "company": "Infosys", "package_lpa": 9.5,
    },
    {
        "id": "S002", "name": "Priya Verma", "branch": "Electronics & Communication",
        "cgpa": 7.9, "attendance": 75, "backlogs": 1,
        "skills": ["Embedded C", "MATLAB", "Arduino", "PCB Design"],
        "projects": ["Smart Home Automation", "IoT Weather Station"],
        "internships": [],
        "placed": False, "company": None, "package_lpa": None,
    },
    {
        "id": "S003", "name": "Rohan Mehta", "branch": "Mechanical Engineering",
        "cgpa": 6.8, "attendance": 65, "backlogs": 2,
        "skills": ["AutoCAD", "SolidWorks", "MATLAB"],
        "projects": ["Hydraulic Arm Design", "Wind Turbine Prototype"],
        "internships": [],
        "placed": False, "company": None, "package_lpa": None,
    },
    {
        "id": "S004", "name": "Sneha Kapoor", "branch": "Computer Science",
        "cgpa": 9.2, "attendance": 92, "backlogs": 0,
        "skills": ["Java", "Spring Boot", "React", "AWS", "Docker"],
        "projects": ["Hospital Management System", "Cloud File Storage App"],
        "internships": ["Amazon SDE Intern (2024)", "Startup Intern (2023)"],
        "placed": True, "company": "Amazon", "package_lpa": 24.0,
    },
    {
        "id": "S005", "name": "Arjun Nair", "branch": "Information Technology",
        "cgpa": 7.5, "attendance": 80, "backlogs": 0,
        "skills": ["JavaScript", "Node.js", "MongoDB", "HTML", "CSS"],
        "projects": ["Portfolio Website", "Chat Application"],
        "internships": ["TCS Intern (2024)"],
        "placed": True, "company": "TCS", "package_lpa": 7.0,
    },
    {
        "id": "S006", "name": "Meera Iyer", "branch": "Data Science",
        "cgpa": 8.3, "attendance": 85, "backlogs": 0,
        "skills": ["Python", "R", "Tableau", "Power BI", "SQL"],
        "projects": ["Sales Forecasting Model", "Customer Churn Analysis"],
        "internships": ["Flipkart Data Analyst Intern (2024)"],
        "placed": True, "company": "Wipro", "package_lpa": 11.0,
    },
    {
        "id": "S007", "name": "Karan Bhatia", "branch": "Civil Engineering",
        "cgpa": 6.2, "attendance": 60, "backlogs": 3,
        "skills": ["AutoCAD", "Revit", "MS Project"],
        "projects": ["Bridge Design Model", "Green Building Concept"],
        "internships": [],
        "placed": False, "company": None, "package_lpa": None,
    },
    {
        "id": "S008", "name": "Divya Singh", "branch": "Computer Science",
        "cgpa": 8.0, "attendance": 78, "backlogs": 0,
        "skills": ["C++", "Data Structures", "Algorithms", "Python"],
        "projects": ["Library Management System", "Compiler Design Mini-Project"],
        "internships": ["Cognizant Intern (2023)"],
        "placed": True, "company": "Cognizant", "package_lpa": 8.0,
    },
    {
        "id": "S009", "name": "Nikhil Gupta", "branch": "Electrical Engineering",
        "cgpa": 7.1, "attendance": 72, "backlogs": 1,
        "skills": ["PLC Programming", "SCADA", "MATLAB", "Power Systems"],
        "projects": ["Solar Panel Optimization", "Smart Grid Simulation"],
        "internships": ["BHEL Intern (2024)"],
        "placed": False, "company": None, "package_lpa": None,
    },
    {
        "id": "S010", "name": "Ananya Reddy", "branch": "Artificial Intelligence",
        "cgpa": 9.5, "attendance": 95, "backlogs": 0,
        "skills": ["Python", "TensorFlow", "NLP", "Computer Vision", "PyTorch"],
        "projects": ["Face Recognition System", "Chatbot for Customer Support"],
        "internships": ["Microsoft AI Intern (2024)", "IISc Research Intern (2023)"],
        "placed": True, "company": "Microsoft", "package_lpa": 42.0,
    },
]

# ─────────────────────────────────────────────
#  HELPER FUNCTIONS
# ─────────────────────────────────────────────

def find_student(name_query):
    name_query = name_query.lower()
    for s in students:
        if name_query in s["name"].lower():
            return s
    return None

def placed_students():
    return [s for s in students if s["placed"]]

def unplaced_students():
    return [s for s in students if not s["placed"]]

def eligible_students(min_cgpa=6.5, max_backlogs=0, min_attendance=75):
    return [
        s for s in students
        if s["cgpa"] >= min_cgpa
        and s["backlogs"] <= max_backlogs
        and s["attendance"] >= min_attendance
    ]

def students_by_branch(branch_query):
    branch_query = branch_query.lower()
    return [s for s in students if branch_query in s["branch"].lower()]

def students_with_skill(skill_query):
    skill_query = skill_query.lower()
    return [s for s in students if any(skill_query in sk.lower() for sk in s["skills"])]

def top_students(n=3):
    return sorted(students, key=lambda s: s["cgpa"], reverse=True)[:n]

def format_student_summary(s):
    placed_info = "Placed at {} ({} LPA)".format(s["company"], s["package_lpa"]) if s["placed"] else "Not yet placed"
    internship_info = ", ".join(s["internships"]) if s["internships"] else "None"
    return (
        "\n  Name     : {} ({})".format(s["name"], s["id"])
        + "\n  Branch   : {}".format(s["branch"])
        + "\n  CGPA     : {}  |  Attendance: {}%  |  Backlogs: {}".format(s["cgpa"], s["attendance"], s["backlogs"])
        + "\n  Skills   : {}".format(", ".join(s["skills"]))
        + "\n  Projects : {}".format(", ".join(s["projects"]))
        + "\n  Interns  : {}".format(internship_info)
        + "\n  Status   : {}".format(placed_info)
    )

# ─────────────────────────────────────────────
#  CHATBOT RESPONSE LOGIC (keyword matching)
# ─────────────────────────────────────────────

BRANCH_MAP = {
    "computer science": "Computer Science", "cse": "Computer Science", "cs": "Computer Science",
    "electronics": "Electronics", "ece": "Electronics",
    "mechanical": "Mechanical", "mech": "Mechanical",
    "civil": "Civil",
    "electrical": "Electrical", "ee": "Electrical",
    "information technology": "Information Technology", "it": "Information Technology",
    "data science": "Data Science",
    "artificial intelligence": "Artificial Intelligence", "ai": "Artificial Intelligence",
}

SKILL_LIST = [
    "python", "java", "javascript", "c++", "react", "django", "sql",
    "machine learning", "ml", "nlp", "aws", "docker", "matlab", "autocad",
    "tableau", "power bi", "node", "spring", "tensorflow", "pytorch",
    "data structures", "algorithms", "embedded", "arduino", "plc", "scada",
    "solidworks", "revit",
]

def chatbot_response(user_input):
    query = user_input.lower().strip()
    tokens = set(query.split())

    # --- Greetings ---
    if any(w in tokens for w in ["hi", "hello", "hey"]):
        return (
            "Hello! I am the Placement Cell Assistant.\n"
            "I can help with placement info, CGPA, skills, eligibility, and more.\n"
            "Type 'help' to see supported questions."
        )

    # --- Help ---
    if "help" in tokens or "menu" in tokens:
        return (
            "Supported Questions:\n"
            "  1. How many students are placed?\n"
            "  2. Who are the placed students?\n"
            "  3. Who are the unplaced students?\n"
            "  4. Who are the top students by CGPA?\n"
            "  5. Who is eligible for campus placements?\n"
            "  6. Show students from [branch] (e.g. CSE, ECE)\n"
            "  7. Who knows [skill]? (e.g. Python, Java)\n"
            "  8. Tell me about [student name]\n"
            "  9. What is the highest package?\n"
            " 10. What is the average CGPA?\n"
            " 11. How many students have backlogs?\n"
            " 12. Who did internships?\n"
            " 13. How many total students are there?\n"
        )

    # --- Placed count ---
    if ("how many" in query or "count" in query) and "placed" in query:
        p = placed_students()
        return "{} out of {} students are placed.".format(len(p), len(students))

    # --- Placed list ---
    if ("who" in query or "list" in query or "show" in query) and "placed" in query and "not" not in query and "un" not in query:
        p = placed_students()
        result = "Placed Students ({}):\n".format(len(p))
        for s in p:
            result += "  - {} -> {} @ {} LPA\n".format(s["name"], s["company"], s["package_lpa"])
        return result.strip()

    # --- Unplaced list ---
    if "unplaced" in query or "not placed" in query:
        u = unplaced_students()
        if not u:
            return "All students are placed!"
        result = "Unplaced Students ({}):\n".format(len(u))
        for s in u:
            result += "  - {} ({}) | CGPA: {}\n".format(s["name"], s["branch"], s["cgpa"])
        return result.strip()

    # --- Top students ---
    if ("top" in query or "best" in query or "topper" in query) and ("cgpa" in query or "student" in query or "rank" in query):
        top = top_students(3)
        result = "Top 3 Students by CGPA:\n"
        for i, s in enumerate(top, 1):
            result += "  {}. {} - {} CGPA ({})\n".format(i, s["name"], s["cgpa"], s["branch"])
        return result.strip()

    # --- Eligibility ---
    if "eligible" in query or "eligib" in query or "criteria" in query:
        el = eligible_students()
        result = "Eligibility: CGPA >= 6.5 | No backlogs | Attendance >= 75%\n"
        result += "{} student(s) are eligible:\n".format(len(el))
        for s in el:
            result += "  - {} (CGPA: {}, Attendance: {}%)\n".format(s["name"], s["cgpa"], s["attendance"])
        return result.strip()

    # --- Highest package ---
    if "highest" in query or "maximum" in query or "best package" in query or "top package" in query:
        p_list = [s for s in students if s["placed"]]
        if not p_list:
            return "No placement data available yet."
        best = max(p_list, key=lambda s: s["package_lpa"])
        return "Highest Package: {} LPA\nStudent : {} ({})\nCompany : {}".format(
            best["package_lpa"], best["name"], best["branch"], best["company"]
        )

    # --- Average CGPA ---
    if "average" in query and "cgpa" in query:
        avg = sum(s["cgpa"] for s in students) / len(students)
        return "Average CGPA of all students: {:.2f}".format(avg)

    # --- Backlogs ---
    if "backlog" in query:
        with_bl = [s for s in students if s["backlogs"] > 0]
        if not with_bl:
            return "No student has any backlogs."
        result = "Students with backlogs ({}):\n".format(len(with_bl))
        for s in with_bl:
            result += "  - {} | {} backlog(s) | {}\n".format(s["name"], s["backlogs"], s["branch"])
        return result.strip()

    # --- Internships ---
    if "intern" in query:
        with_i = [s for s in students if s["internships"]]
        result = "Students with Internships ({}):\n".format(len(with_i))
        for s in with_i:
            result += "  - {}: {}\n".format(s["name"], ", ".join(s["internships"]))
        return result.strip()

    # --- Branch filter ---
    for kw, branch_name in BRANCH_MAP.items():
        if kw in query and any(w in query for w in ["student", "show", "list", "who", "from", "branch"]):
            branch_list = students_by_branch(branch_name)
            if not branch_list:
                return "No students found in {}.".format(branch_name)
            result = "Students in {} ({}):\n".format(branch_name, len(branch_list))
            for s in branch_list:
                tag = "Placed at {}".format(s["company"]) if s["placed"] else "Unplaced"
                result += "  - {} | CGPA: {} | {}\n".format(s["name"], s["cgpa"], tag)
            return result.strip()

    # --- Skill filter ---
    for skill in SKILL_LIST:
        if skill in query and any(w in query for w in ["who", "knows", "have", "with", "skill"]):
            skill_list = students_with_skill(skill)
            if not skill_list:
                return "No students found with skill: {}".format(skill)
            result = "Students who know '{}' ({}):\n".format(skill.title(), len(skill_list))
            for s in skill_list:
                result += "  - {} ({})\n".format(s["name"], s["branch"])
            return result.strip()

    # --- Individual student lookup ---
    for trigger in ["tell me about", "info about", "details of", "who is", "profile of", "show me"]:
        if trigger in query:
            name_part = query.replace(trigger, "").strip()
            student = find_student(name_part)
            if student:
                return "Student Profile:" + format_student_summary(student)
            return "Could not find a student matching '{}'. Please check the name.".format(name_part)

    # Direct first-name match
    for s in students:
        fname = s["name"].split()[0].lower()
        if fname in tokens:
            return "Student Profile:" + format_student_summary(s)

    # --- Total students ---
    if "total" in query and "student" in query:
        return "Total students in the dataset: {}".format(len(students))

    # --- Exit ---
    if any(w in tokens for w in ["exit", "quit", "bye", "goodbye"]):
        return "Goodbye! Best of luck with your placements!"

    # --- Default ---
    return (
        "Sorry, I did not understand that query.\n"
        "I can only answer predefined placement-related questions.\n"
        "Type 'help' to see the list of supported questions."
    )

# ─────────────────────────────────────────────
#  MAIN LOOP
# ─────────────────────────────────────────────

def main():
    print("=" * 60)
    print("   College Placement Cell AI Assistant")
    print("=" * 60)
    print("  Ask a placement-related question below.")
    print("  Type 'help' for supported questions.")
    print("  Type 'exit' to quit.")
    print("=" * 60)

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not user_input:
            print("Please enter a query.")
            continue

        response = chatbot_response(user_input)
        print("\nAssistant:", response)

        if any(w in user_input.lower() for w in ["exit", "quit", "bye", "goodbye"]):
            break

    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()

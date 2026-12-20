attendance = []

def mark_attendance(student_name, course_name, status):
    attendance.append([student_name, course_name, status])
    print(student_name, "marked", status, "for", course_name)

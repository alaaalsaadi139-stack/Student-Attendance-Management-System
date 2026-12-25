print("STUDENT ATTENDANCE MANAGEMENT SYSTEM")
print("------------------------------------")

students = []

number_of_students = int(input("Enter number of students: "))

for i in range(number_of_students):
    student_name = input("Enter student name: ")
    student_id = input("Enter student ID: ")

    total_days = int(input("Enter total recorded days: "))
    present_days = int(input("Enter present days: "))

    if total_days > 0:
        attendance_percentage = (present_days / total_days) * 100
    else:
        attendance_percentage = 0

    students.append({
        "name": student_name,
        "id": student_id,
        "percentage": attendance_percentage
    })

print("\nAttendance Records")
print("------------------")

for student in students:
    print("Name:", student["name"])
    print("ID:", student["id"])
    print("Attendance Percentage:", student["percentage"], "%")
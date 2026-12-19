import csv
import json

with open("Student_Record_Management/supplementary.json", "r") as file:
    extra_data = json.load(file)

print(extra_data)
def calculate_total(row):
    total = int(row["python"]) + int(row["java"]) + int(row["dbms"])
    return total

students = []

with open("Student_Record_Management/students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total = calculate_total(row)

        if total >= 270:
            grade = "A"
        elif total >= 240:
            grade = "B"
        elif total >= 210:
            grade = "C"
        else:
            grade = "D"


        student = {
            "name": row["name"],
            "total": total,
            "grade": grade
        }
        student["department"]=extra_data[row["name"]]["department"]
        student["year"]=extra_data[row["name"]]["year"]
        students.append(student)

with open("Student_Record_Management/result.json", "w") as file:
    json.dump(students, file, indent=4)

print("Data saved successfully!")
print(students)
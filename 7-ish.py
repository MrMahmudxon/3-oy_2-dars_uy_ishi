students = {
    "Ali": 70,
    "Vali": 85,
    "Sami": 60,
    "Hasan": 95
}

new_students = {}

for key, value in students.items():
    if value >= 80:
        new_students[key] = value

print(new_students)
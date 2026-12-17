students = {
    "Ali": 75,
    "Vali": 90,
    "Sami": 45,
    "Hasan": 85,
    "Olim": 55,
    "Karim": 95
}

print("O'quvchilar soni:", len(students))


total = sum(students.values())
print("Umumiy ball:", total)


average = total / len(students)
print("O'rtacha ball:", average)


new_students = {}

for key, value in students.items():
    if value >= 60:
        new_students[key] = value

print("O'tgan o'quvchilar:", new_students)


top = max(students, key=students.get)

print("Eng yuqori ball:", top, students[top])


print("Ismlar:", students.keys())

test = students.copy()
test.pop("Karim")
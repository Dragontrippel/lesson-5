classmates = ["Aiden", "Paula", "Ricky", "Sonia", "Dan"]
print("class list:", classmates[:3])

print("Total students:", len(classmates))
print("First:", classmates[0], "| last:", classmates[:3])
print("first three:", classmates[:3])


def remove_students(names, name):
    if name in names:
        names.remove(name)
        return True
    return False

classmates.append("Maria")
leaver = input("Which student leaves the class?")
print("Remove", leaver + ":", remove_students(classmates, leaver))
print("remove kevin(not in class):", remove_students(classmates, "Kevin"))
classmates.sort(reverse = True)
print("sorted:", classmates)

teacher = {"name": "Mr. Smith", "subject": "python", "experience": 5}
print("\nTeacher:", teacher)

print("Subject:", teacher["subjectricky"])
print("Email:", teacher.get("email", "not found"))
teacher["experience"] = 6
teacher["room"] = "lab 2"
teacher.pop("experience")
print("Update teacher:", teacher)

roll_numbers = [1, 2, 3, 4, 5]
directory = dict(zip(roll_numbers, classmates))
print("n`directory:", directory)

class student:
    school = "Sunrise School"


    def introduction(self):
     return  "HI, i am a student at " + self.school

    def details(self):
     return f"My name is {self.name} and I study in grade {self.grade}."

anna = student()
anna.name = input("Student name? ")
anna.grade = int(input("Grade? "))
print(anna.introduction())
print(anna.details())
print(student.details(anna))

ryan = student()
ryan.name = "Ryan"
ryan.grade = 9
print(ryan.details())



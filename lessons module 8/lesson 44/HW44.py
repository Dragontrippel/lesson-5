card = ("Maya", 9, "B")


print("Student:", card[0])  
print("Grade and section:", card[1:])

monday_list = ["Maths", "Science", "English", "Maths", "Art"]
tuesday_list = ["Maths", "History", "English", "Music", "History"]

monday = set(monday_list)
tuesday = set(tuesday_list)
print("Monday:", len(monday), sorted(monday))


monday.discard("Art")
monday.discard("Dance")
tuesday.add("Computing")
print("Monday:", sorted(monday))
print("Tuesday:", sorted(tuesday))                 


print("Both days:", sorted(monday.intersection(tuesday)))
print("Either day:", sorted(monday.union(tuesday)))
print("Only Monday:", sorted(monday.difference(tuesday)))
print("One day:", sorted(monday.symmetric_difference(tuesday)))

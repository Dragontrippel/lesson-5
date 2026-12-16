class parrot:
    species = "bird"

    def __init__(self, name, age):
        self.name = name
        if age < 0:
            age = 0
        self.age = age

parrot_name = input("name of the first parrot?")
blu = parrot(parrot_name, 2)
woo = parrot("woo", 10)
print(blu.name, "is a", blu.species)
print(woo.name, "is also a", parrot.species)
print(blu.name, "is", blu.age, "years old")
print(woo.name, "is", woo.age, "years old")

ghost = parrot("ghost", -3)
print(ghost.name, "is", ghost.age, "years old")
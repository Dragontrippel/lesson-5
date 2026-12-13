Sushi = ("Sushi", "Japanese", 15, "large")
burrito = ("chicken burrito", "mexican", 40, "hard")
all_recipes = (Sushi, burrito)
print("Recipe 1:", Sushi)

print("name:", Sushi[0], "| Level:", Sushi[-1])
print("Burrito time:", all_recipes[1][2])
print("Cuisine and minutes:", Sushi[1:3])

print("Sushi card:")
for detail in Sushi:
    print(" -", detail)

Sushi_list = ["seaweed", "rice", "cucumber","carrot", "zalm"]
burrito_items = {"rice", "oregano", "garlic", "onion", "tomato", "spices"}
Sushi_items = set(Sushi_list)
print("sushi items:", len(Sushi_items), sorted(Sushi_items))

extra = input("Add one ingredient to the Sushi: ")
Sushi_items.add(extra)
Sushi_items.discard("carrot")
Sushi_items.discard("crab")
print("Updated sushi items:", sorted(Sushi_items))

every_item = Sushi_items.union(burrito_items)
shared = Sushi_items.intersection(burrito_items)
only_sushi = Sushi_items.difference(burrito_items)
not_shared = Sushi_items.symmetric_difference(burrito_items)
print("Every item:", sorted(every_item))
print("Shared:", sorted(shared))
print("Only shared:", sorted(only_sushi))
print("Not shared", sorted(not_shared))



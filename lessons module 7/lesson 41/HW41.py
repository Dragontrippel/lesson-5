print("How many times do you want to see the fibonacci series?")

amount = int(input("Enter a number: "))

if amount < 0:
    print("Sorry, the series does not exist for negative numbers.")
elif amount >= 20:
    print("Sorry, the number you have given is too high. Try a number under 20.")
else:
    print("Perfect, you have given a good choice!")
    a = 0
    b = 1
    for _ in range(amount):
        print(a)
        a, b = b, a + b

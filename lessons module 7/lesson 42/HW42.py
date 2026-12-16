import turtle


screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Colour Loop Artwork")


board = turtle.Turtle()
board.speed("fastest")
board.hideturtle()
board.pensize(2)


def draw_petal(size, colour):
    board.color(colour)
    board.begin_fill()

    for _ in range(2):
        board.circle(size, 60)
        board.left(120)

    board.end_fill()




colours = ["red", "orange", "yellow", "lime", "cyan", "blue", "magenta"]

for i in range(36):
    draw_petal(200, colours[i % len(colours)])
    board.right(10)



board.penup()
board.goto(0, -25)
board.pendown()

board.color("black")
board.begin_fill()
board.circle(50)
board.end_fill()


turtle.done()
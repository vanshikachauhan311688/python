import turtle

# Create a Turtle object
t = turtle.Turtle()

# Draw a square
for _ in range(4):
    t.forward(100)  # Move the turtle forward by 100 units
    t.right(90)     # Turn the turtle right by 90 degrees

# Keep the window open until it's closed by the user
turtle.done()
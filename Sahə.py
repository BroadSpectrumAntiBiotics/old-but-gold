Figure = str(input("Type the name of the figure whose area you want to find (Square, Rectangle, Circle, Cylinder.): "))

if Figure == "Square":
    square = float(input("Enter any side of the square: "))
    print(square * square)
elif Figure == "Rectangle":
    rectangle = float(input("Enter the length of one side of the rectangle: "))
    rectangleS2 = float(input("Enter the width of one side of the rectangle: "))
    print(rectangle * rectangleS2)
elif Figure == "Circle":
    circleR = float(input("Enter the radius of the circle: "))
    circleR2 = circleR * circleR
    pi = float(3.14)
    print(circleR2 * pi)
elif Figure == "Cylinder":
    SqOfCylinder = float(input("Enter the rectangle's width of cylinder: "))
    SqOfCylinder2 = float(input("Enter the rectangle's length of cylinder: "))
    CircleOfC = float(input("Enter the radius of the one circle: "))
    sum1 = ((CircleOfC * CircleOfC) * float(3.14)) * 2
    sum2 = SqOfCylinder * SqOfCylinder2
    print(sum1 + sum2)

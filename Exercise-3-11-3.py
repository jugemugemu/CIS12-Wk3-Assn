def triangle(brick, height):
    for unit in range(int(height)):
        print(brick * (unit + 1))
    print()

triangle("L", 5)
triangle("=", 20)
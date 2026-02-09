def rectangle(brick, width, height):
    for unit in range(int(height)):
        print(brick * int(width))
    print()

rectangle('H', 5, 4)
rectangle("#", 20, 5)
def bottle_verse(bottles):
    print(f"{bottles} bottles of beer on the wall")
    print(f"{bottles} bottles of beer")
    print("Take one down, pass it around")
    print(f"{bottles - 1} bottles of beer on the wall")
    print()
    # Says "1 bottles", not "1 bottle"

def bottle_song(bottles):
    for bottle in range(bottles, 0, -1):
        bottle_verse(bottle)

bottle_song(99)
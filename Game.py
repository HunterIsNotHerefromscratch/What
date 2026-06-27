import time
import random

score = 0
while True:
    print ("Score", score)
    print("     😀")

    choice = input("left or right? ")

    if choice == "right":
        text = "          😀"
        wow = 1
    else:
        text = "😀"
        wow = 2

    time.sleep(1)

    where = random.randint(1, 2)

    if where == 1:
        print("        👾")
    else:
        print("👾")

    if where == wow:
        print ("you lost")
        score = score - random.randint (1, 2)
    else:
        score = score + random.randint (1, import

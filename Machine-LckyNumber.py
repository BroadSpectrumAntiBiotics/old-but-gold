import random

N = 0

while not N == int(3):
    N = N + 1
    lucky_number = random.randint(1, 10)
    user_number = random.randint(1, 10)
    if not lucky_number == user_number:
        print("NO!")
    if user_number == lucky_number:
        print("YES!")

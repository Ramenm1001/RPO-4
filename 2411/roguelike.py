import random

player = [100, 20]
#         health, attack

enemy = []


x = random.choice(enemy)

while True:
    act = input("=")
    if act == "1":
        while True:
            print("1 - улучшить HP")
            print("2 - улучшить атаку")
            print("3 - выход")
            act = input("=")
            if act == 1:
                player[0] += 3
            elif act == 2:
                player[1] += 1
            elif act == 3:
                break
    if act == 2:
        # Влад Савельев
        pass
    if act == 3:
        #
        pass

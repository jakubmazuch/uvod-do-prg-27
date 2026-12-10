import math


def vzdalenost(x, y):
    return math.sqrt(x**2 + y**2)


bod1 = (3, 4)   # n-tice
bod2 = {"x": 5, "y": 12} # dict - slovnik

print(vzdalenost(bod1[0], bod1[1]))
print(vzdalenost(bod2["x"], bod2["y"]))

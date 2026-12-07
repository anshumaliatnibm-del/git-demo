
import math

def area(radius):
    return math.pi * radius **2

def circumferemnce(radius):
    return 2 * math.pi * radius

if __name__ =='__main__':
    radius = 2
    circle_area = area(radius)
    circle_circumferemnce = circumferemnce(radius)
    print(f"Area circle : {circle_area}")
    print(f"Circumferemnce  circle : {circle_circumferemnce}")

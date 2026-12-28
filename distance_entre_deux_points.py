import math

def get_input(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("Error: that isn't a valid number!")

def main():
    x1 = get_input("x1 : ")
    y1 = get_input("y1 : ")
    x2 = get_input("x2 : ")
    y2 = get_input("y2 : ")
    print("Distance :", math.sqrt((x2 - x1)**2 + (y2 - y1)**2))

main()

def get_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("Error: that isn't a valid number!")

def main():
    monton = get_int("Monnaie à rendre : ")

    billets_50 = monton // 50
    rest = monton % 50
    billets_20 = rest // 20
    rest = rest % 20
    pieces_10 = rest // 10
    rest = rest % 10
    pieces_5 = rest // 5
    rest = rest % 5
    pieces_2 = rest // 2
    pieces_1 = rest % 2

    print(f"Billets de 50 : {billets_50}")
    print(f"Billets de 20 : {billets_20}")
    print(f"Pièces de 10 : {pieces_10}")
    print(f"Pièces de 5 : {pieces_5}")
    print(f"Pièces de 2 : {pieces_2}")
    print(f"Pièces de 1 : {pieces_1}")

main()

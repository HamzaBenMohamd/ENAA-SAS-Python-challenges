def get_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("Error: that isn't a valid number!")

def main():
    total_seconds = get_int("Durée en secondes : ")
    hours = total_seconds // 3600
    remaining_seconds = total_seconds % 3600
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60

    print(f"{hours} h {minutes:02d} min {seconds:02d} s")

main()

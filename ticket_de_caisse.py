def get_str(msg: str) -> str:
    while True:
        user_msg = input(msg).strip()
        if user_msg:
            break
    return user_msg

def get_float(msg: str) -> float:
    while True:
        try:
            return float(input(msg).strip())
        except ValueError:
            print("Error: that isn't a valid number!")

def main():
    article  = get_str("Article: ")
    prix     = get_float("Prix: ")
    quantite = int(get_float("Quantite: "))
    remise   = get_float("Remise en % : ")

    total = prix * quantite
    discount = (total * remise) / 100

    print(f"{quantite} x {article}")
    print(f"Total   : {total:.2f} DH")
    print(f"Remise   : {discount:.2f} DH")
    print(f"A payer : {total - discount:.2f} DH")

main()

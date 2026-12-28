
def main():
    article  = input("Article: ")
    prix     = float(input("Prix: "))
    quantite = int(input("Quantite: "))
    remise   = float(input("Remise en % : "))

    print(f"{quantite} x {article}")
    total = prix * quantite
    discount = (total * remise) / 100

    print(f"Total   : {total:.2f} DH")
    print(f"Remis   : {discount:.2f} DH")
    print(f"A payer : {total - discount:.2f} DH")

main()

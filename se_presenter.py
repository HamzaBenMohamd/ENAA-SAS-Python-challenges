def get_str(msg: str) -> str:
    while True:
        user_msg = input(msg).strip()
        if user_msg:
            break
    return user_msg

def get_int():
    while True:
        try:
            age = int(get_str("enter your age: "))
            break
        except ValueError:
            print("Error: that isn't a valid number!")
    return age

def main():
        name = get_str("enter your name: ")
        age = get_int()
        print(f"Bonjour {name}, tu as {age} ans.")

main()

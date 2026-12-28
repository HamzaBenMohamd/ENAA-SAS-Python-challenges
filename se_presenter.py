def get_input(msg: str) -> str:
    while True:
        user_msg = input(msg).strip()
        if user_msg:
            break
    return user_msg

def main():
    name = get_input("enter your name: ")
    age = int(get_input("enter your age: "))
    print(f"Bonjour {name}, tu as {age} ans.")

main()

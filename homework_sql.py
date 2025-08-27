def print_menu():
    print("===== Welcome to CRM Application =====")
    print("[S]how: Show all users info")
    print("[A]dd: Add new user")
    print("[Q]uit: Quit The Application")
    print("======================================")


def show_users(users):
    if not users:
        print("(no users)")
        return
    for u in users:
        print(f"Name: {u['name']} Age: {u['age']}")


def input_nonempty(prompt):
    while True:
        s = input(prompt).strip()
        if s:
            return s
        print("Input cannot be empty. Please try again.")


def input_age(prompt):
    while True:
        s = input(prompt).strip()
        if s.isdigit() and int(s) >= 0:
            return int(s)
        print("Age must be a non-negative integer. Please try again.")


def main():
    # 初期データ
    users = [
        {"name": "Bob", "age": 15},
        {"name": "Tom", "age": 57},
        {"name": "Ken", "age": 73},
    ]

    while True:
        print_menu()
        cmd_raw = input("Your command > ").strip()
        cmd = cmd_raw.upper()

        if cmd in ("S", "SHOW"):
            show_users(users)
        elif cmd in ("A", "ADD"):
            name = input_nonempty("New user name > ")
            age = input_age("New user age > ")
            users.append({"name": name, "age": age})
            print(f"Add new user: {name}")
        elif cmd in ("Q", "QUIT"):
            print("Bye!")
            break
        else:
            # 仕様例にならって小文字でエコー
            print(f"{cmd_raw.lower()}: command not found")


if __name__ == "__main__":
    main()


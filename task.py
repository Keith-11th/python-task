def get_user_name() -> str:
    return input("Enter your name: ").strip()


def greet_user(name: str) -> None:
    for _ in range(3):
        print(f"Hello, {name}!")


def main() -> None:
    try:
        user_name = get_user_name()
        if user_name:
            greet_user(user_name)
        else:
            print("No name entered.")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
    except Exception as e:
        print(f"An error occurred: {e}")
if __name__ == "__main__":
    main()

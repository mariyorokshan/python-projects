def main():
    x = input("Greeting: ")
    x = x.strip().lower()

    output = value(x)
    print(f"${output}")



def value(greeting):
    if greeting.startswith("hello"):
        return 0
    elif greeting.startswith("h"):
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()

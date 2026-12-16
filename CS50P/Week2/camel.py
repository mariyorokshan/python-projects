def main():
    name = (input("camelCase: "))
    print("snake_case: " + convert(name))


def convert(name):
    result = ""

    for char in name:
        if char.isupper():
            result += "_" + char.lower()
        else:
            result += char

    return result

if __name__ == "__main__":
    main()

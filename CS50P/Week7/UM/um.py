import re

def main():
    print(count(input("Text: ")))


def count(s):

    um = re.findall(r"(\bum\b)", s, flags = re.IGNORECASE)

    number = 0

    for _ in um:
        number += 1

    return number

if __name__ == "__main__":
    main()

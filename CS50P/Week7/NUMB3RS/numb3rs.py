import re

def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    if (matches :=  re.match(r"^([0-9])\.([0-9])\.([0-9])\.([0-9])$", ip)):
        for i in matches.groups():
            i = int(i)
            if i < 0 or i > 255:
                return False

        return True

    return False

if __name__ == "__main__":
    main()

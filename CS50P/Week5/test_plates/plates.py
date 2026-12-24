def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if s.isalnum():
        if s[0:2].isalpha():
            if 2 <= len(s) <= 6:
                text = ""
                number_seen = False

                for char in s:
                    if char.isdigit():
                        text += char
                        number_seen = True
                    elif number_seen and char.isalpha():
                        return False

                    if text.startswith("0"):
                        return False

                return True
    else:
        return False

if __name__ == "__main__":
    main()

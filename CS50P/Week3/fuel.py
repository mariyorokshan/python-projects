is_valid = True
percent = 0

while is_valid:
    try:
        f = input("Fraction: ")
        f = f.split("/")

        x = int(f[0])
        y = int(f[1])

        if x <= y and y != 0 and x >= 0:
            percent = round((x / y) * 100)
            break

    except (ValueError, ZeroDivisionError):
        pass

if percent <= 1:
    print("E")
elif percent >= 99:
    print("F")
else:
    print(f"{percent}%")

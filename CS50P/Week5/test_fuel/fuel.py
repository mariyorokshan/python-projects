def main():
    percent = 0
    f = input("Fraction: ")
    percent = convert(f)

    answer = gauge(percent)
    print(answer)


def convert(fraction):
    f = fraction.split("/")

    x = int(f[0])
    y = int(f[1])

    if y == 0:
        raise ZeroDivisionError("Y cannot be 0")

    if x > y:
        raise ValueError("Value Error")

    return round((x / y) * 100)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()

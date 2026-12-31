import re

def main():
    print(convert(input("Hours: ")))


def convert(s):

    time  = re.fullmatch(r"(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)", s)

    if time is None:
        raise ValueError("Invalid")

    time = list(time.groups())

    for i in range(len(time)):
        if time[i] is not None and time[i].isdigit():
            time[i] = int(time[i])

    if time[1] is None:
        time[1] = 0

    if time[4] is None:
        time[4] = 0

    if not (0 <= time[0] <= 12 and 0 <= time[3] <= 12):
        raise ValueError("Invalid")

    if not (0 <= time[1] <= 59 and 0 <= time[4] <= 59):
        raise ValueError("Invalid")

    if time[2] == "PM" and time[0] != 12:
        time[0] += 12

    elif time[2] == "AM" and time[0] == 12:
            time[0] = 0

    if time[5] == "PM" and time[3] != 12:
        time[3] += 12

    elif time[5] == "AM" and time[3] == 12:
        time[3] = 0

    return f"{time[0]:02}:{time[1]:02} to {time[3]:02}:{time[4]:02}"


if __name__ == "__main__":
    main()

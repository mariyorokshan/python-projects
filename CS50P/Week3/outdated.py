months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
while True:
    try:
        date = input("Date: ")
        if "/" in date:
            date = date.replace("/"," ")
            month, day, year = date.split()

            if not month.isdigit():
                continue

            month = int(month)
            day = int(day)
            year = int(year)


        elif "," in date:
            date = date.replace(","," ")
            month, day, year = date.split()
            month = months.index(month)
            month = month + 1
            day = int(day)
            year = int(year)

        else:
            continue

        if 1 > month or month > 12 or 1 > day or day > 31:
            continue

        break

    except(ValueError,TypeError):
        pass

print(f"{year}-{month:02}-{day:02}")

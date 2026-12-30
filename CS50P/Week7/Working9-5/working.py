import re

def main():
    print(convert(input("Hours: ")))

def convert(s):

    time = re.match(r"([\d]):?([\d{1,2}])? ([AM | PM]) to ([\d]):?([\d{1,2}])? ([AM | PM])", s)
    numbers = []

    if len(time.groups()) == 6:

        for i in time.groups():
            if i.isdigit():
                i = int(i)
            numbers.append(i)

        if numbers[0] > 12 or numbers[3] > 12:
            raise ValueError ("Invalid")

        if numbers[1] > 59 or numbers[4] > 59:
            raise ValueError ("Invalid")

        if numbers[2] == "PM":
            if not numbers[0] == 12:
                numbers[0] += 12

        if numbers[5] == "PM":
            if not numbers[3] == 12:
                numbers[3] += 12

        return f"{numbers[0]}:{numbers[1]} to {numbers[3]}:{numbers[4]}"


    if len(time.groups()) == 4:

        for i in time.groups():
            if i.isdigit():
                i = int(i)
            numbers.append(i)

        if numbers[0] > 12 or numbers[3] > 12:
            raise ValueError ("Invalid")

        if numbers[1] == "PM":
            if not numbers[0] == 12:
                numbers[0] += 12

        if numbers[3] == "PM":
            if not numbers[2] == 12:
                numbers[2] += 12

        return f"{numbers[0]}:{numbers[1]} to {numbers[3]}:{numbers[4]}"


    if len(time.groups()) == 5:

        for i in time.groups():
            if i.isdigit():
                i = int(i)
            numbers.append(i)

        if numbers[1].isdigit():

            if numbers[0] > 12 or numbers[3] > 12:
                raise ValueError ("Invalid")

            if numbers[1] > 59 :
                raise ValueError ("Invalid")

            if numbers[2] == "PM":
                if not numbers[0] == 12:
                    numbers[0] += 12

            if numbers[4] == "PM":
                if not numbers[3] == 12:
                    numbers[3] += 12

            return f"{numbers[0]}:{numbers[1]} to {numbers[3]}:00"

        elif numbers[1].isalpha():

            if numbers[0] > 12 or numbers[2] > 12:
                raise ValueError ("Invalid")

            if numbers[4] > 59 :
                raise ValueError ("Invalid")

            if numbers[1] == "PM":
                if not numbers[0] == 12:
                    numbers[0] += 12

            if numbers[4] == "PM":
                if not numbers[2] == 12:
                    numbers[2] += 12

            return f"{numbers[0]}:00 to {numbers[3]}:{numbers[4]}"


if __name__ == "__main__":
    main()

from datetime import date
import inflect
import sys

def main():
    bod = input("Date of birth: ")
    print(conversion(bod))


def conversion(bod):

    try:
        year, month, day = bod.split("-")

        if year.isdigit():
            year = int(year)
        else:
            sys.exit("Invalid date")

        if month.isdigit():
            month = int(month)
        else:
            sys.exit("Invalid date")

        if day.isdigit():
            day = int(day)
        else:
            sys.exit("Invalid date")

        birthdate = date(year, month, day)
        currentdate = date.today()

        minutes =  ((currentdate - birthdate).total_seconds())/60
        minutes = int(minutes)

        p = inflect.engine()

        words = p.number_to_words(minutes)
        words = words.replace(" and", "").capitalize()

        return f"{words} minutes"

    except ValueError:
        sys.exit("Invalid date")

if __name__ == "__main__":
    main()

import tabulate
import sys
import csv

if len(sys.argv) == 1:
    sys.exit("Too few command-line arguments")

if len(sys.argv) > 2:
    sys.exit("Too many command-line arguemnts")

if not sys.argv[1].endswith(".csv"):
    sys.exit("Not a CSV file")

headers = []
try:
    with open(sys.argv[1]) as file:
        reader = csv.reader(file)
        headers = next(reader)
        rows = list(reader)

    x = tabulate.tabulate(rows, headers=headers, tablefmt = "grid")
    print(x)

except FileNotFoundError:
    sys.exit("File not found")

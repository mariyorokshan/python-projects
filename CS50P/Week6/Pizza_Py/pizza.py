import tabulate
import sys
import csv

if len(sys.argv) == 1:
    sys.exit("Too few command-line arguemnts")

if len(sys.argv) > 2:
    sys.exit("Too many command-line arguemnts")

if not sys.argv[1].endswith(".csv"):
    sys.exit("Not a CSV file")

row = []
headers = []
try:
    with open(sys.argv[1]) as file:
        row = file.next(reader)
        headers = row.split(",")

    x = tabulate.tabulate(sys.argv[1], headers = [headers[0],headers[1],headers[2]], tablefmt = "grid")
    print(x)

except FileNotFoundError:
    sys.exit("File not found")

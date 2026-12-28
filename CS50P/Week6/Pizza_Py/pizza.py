import tabulate
import sys

if len(sys.argv) == 1:
    sys.exit("Too few command-line arguemnts")

if len(sys.argv) > 2:
    sys.exit("Too many command-line arguemnts")

if not sys.argv[1].endswith(".csv"):
    sys.exit("Not a CSV file")

try:
    with open(sys.argv[1]) as file:
        
    x = tabulate(sys.argv[1], headers = [], tablefmt = "grid")
    print(x)

except FileNotFoundError:
    sys.exit("File not found")

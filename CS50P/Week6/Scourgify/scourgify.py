import sys
import csv

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")

if len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

rows = []
firsts = []
lasts = []
houses = []
try:
    with open(sys.argv[1]) as file:
        reader = csv.reader(file)
        headers = next(reader)
        rows = list(reader)
        for row in rows:
            last, first = row[0].split(", ")
            firsts.append(first)
            lasts.append(last)
            houses.append(row[1])

    with open(sys.argv[2],"w",newline="") as file2:
        writer = csv.writer(file2)
        writer.writerow(["first","last","house"])
        for _ in range(len(firsts)):
            writer.writerow([firsts[_],lasts[_],houses[_]])

except (FileNotFoundError, StopIteration):
    sys.exit("Could not read")

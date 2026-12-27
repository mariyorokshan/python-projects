import sys

if len(sys.argv) == 1:
    sys.exit("Too few command-line arguments")

if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

if not sys.argv[1].endswith(".py"):
    sys.exit("Not a Python File.")

lines = []
filtered = []
count = 0

try:
    with open(sys.argv[1]) as file:
        lines = file.readlines()

    for line in lines:
        if not len(line.strip()) == 0:
            if not line.lstrip().startswith("#"):
                count += 1
                filtered.append(line)

    print(count)

except FileNotFoundError:
    sys.exit("File does not exist")


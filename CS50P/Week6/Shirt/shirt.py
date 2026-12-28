import sys
from PIL import Image
from PIL import ImageOps

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")

if len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

if not sys.argv[1].endswith(("jpg","jpeg","png")):
    sys.exit("Invalid inout")

if not sys.argv[2].endswith(("jpg","jpeg","png")):
    sys.exit("Invalid inout")

first, end1 = sys.argv[1].split(".")
second, end2 = sys.argv[2].split(".")

if not end1 == end2:
    sys.exit("Input and output have different extensions")

try:
    with Image.open(sys.argv[1]) as file:
        with Image.open("shirt.png") as shirt:
            resized = ImageOps.fit(file, shirt.size)
            resized.paste(shirt, (0,0), mask = shirt)
            resized.save(sys.argv[2])

except FileNotFoundError:
    sys.exit("File not found")

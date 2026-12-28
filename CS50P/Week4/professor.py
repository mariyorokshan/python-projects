import sys
import random

if len(sys.argv) != 2:
    sys.exit("Error")

if not sys.argv[1].isdigit() and sys.argv[1] > 0:
    sys.exit("Error")

rolls = int(sys.argv[1])
high = 1
low = 6
summed  = 0

for roll in range(rolls):
    number = random.randint(1,6)
    print(f"Roll {roll + 1}: {number}")
    summed += number
    if number > high:
        high = number
    if number < low:
        low = number



print(f"Total rolls: {rolls}")
print(f"Sum: {summed}")
print(f"Highest: {high}")
print(f"Low: {low}")

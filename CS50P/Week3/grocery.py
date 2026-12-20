list = {}
while True:
    try:
        item = input("")
        item = item.lower()

        if item in list:
            list[item] += 1
        else:
            list[item] = 1

    except EOFError:
        break

for items in sorted(list):
    print(list[items], items.upper())


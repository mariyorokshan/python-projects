from inflect import engine

names = []
while True:
    try:
        name = input("Name: ")
        names.append(name)

    except EOFError:
        break

p = engine()

result = p.join(names)
print(f"Adieu, adieu, to {result}")

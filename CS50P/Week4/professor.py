import random


def main():
    n = get_level()
    x = []
    y = []

    # Generate numbers in pairs
    for i in range(10):
        x.append(generate_integer(n))
        y.append(generate_integer(n))

    k = 0
    l = 0
    score = 0

    while True:
        if k == 10 and l == 10:
            break
        else:
            count = 0
            correct_answer = x[k] + y[l]

            while True:
                answer = input(f"{x[k]} + {y[l]} = ")

                if answer.isdigit():
                    answer = int(answer)
                else:
                    print("EEE")
                    count += 1

                    if count == 3:
                        print(f"{x[k]} + {y[l]} = {correct_answer}")
                        k += 1
                        l += 1
                        break

                    continue

                if answer == correct_answer:
                    score += 1
                    k += 1
                    l += 1
                    break

                else:
                    print("EEE")
                    count += 1

                    if count == 3:
                        print(f"{x[k]} + {y[l]} = {correct_answer}")
                        k += 1
                        l += 1
                        break

    print(f"Score: {score}")


def get_level():
    while True:
        level = input("Level: ")

        if level.isdigit() and level in ["1", "2", "3"]:
            return int(level)


def generate_integer(level):
    if level in [1, 2, 3]:
        if level == 1:
            return random.randint(0, 9)
        elif level == 2:
            return random.randint(10, 99)
        else:
            return random.randint(100, 999)

    else:
        raise ValueError("Level entered is incorrect!")


if __name__ == "__main__":
    main()

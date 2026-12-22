from random import randint

while True:
    try:
        n = input("Level: ")
        if not n.isdigit():
            continue
        else:
            n = int(n)
            random = randint(1, n)
            while True:
                guess = input("Guess: ")
                if guess.isdigit() and int(guess) > 1:
                    guess = int(guess)
                    if guess == random:
                        print("Just right!")
                        break
                    elif guess > random:
                        print("Too large!")
                        continue
                    elif guess < random:
                        print("Too small!")
                        continue
                else:
                    continue
        break

    except ValueError:
        pass


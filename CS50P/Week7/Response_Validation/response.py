import validators

def main():
    em = input("What's your email address? ")
    print(validate(em))



def validate(em):

    if validators.email(em):
        return "Valid"
    else:
        return "Invalid"

if __name__ == "__main__":
    main()

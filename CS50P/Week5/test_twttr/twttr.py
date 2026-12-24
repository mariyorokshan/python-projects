def main():
    text = input("Input: ")
    result = shorten(text)
    print("Output: ", result)

def shorten(word):
    result = ""
    for char in word:
        if char in ["A","E","I","O","U","a","e","i","o","u"]:
            result = result
        else:
            result += char
    return result


if __name__ == "__main__":
    main()

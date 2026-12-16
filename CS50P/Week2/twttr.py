text = input("Input: ")
result = ""

for char in text:
    if char in ["A","E","I","O","U","a","e","i","o","u"]:
        result = result
    else:
        result += char

print("Output: ", result)

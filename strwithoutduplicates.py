text = input("enter the string: ")
result = " "
for ch in text:
    if ch in result:
        result += ch
print("string without duplicates:", result)
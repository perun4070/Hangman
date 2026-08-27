a = input()

a = a.replace(",", "")
a = a.replace(".", "")
a = a.replace("?", "")
a = a.replace("!", "")

a = a.lower()

print(a)
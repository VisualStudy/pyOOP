import unicodedata as ud

a = ud.normalize("NFD", "한")
print("한")
print(a)
print(len(a))


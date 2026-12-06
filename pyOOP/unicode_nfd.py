import unicodedata as ud

a = "한"
b = ud.normalize("NFD", a)

print(len(a), len(b))
print(a == b)


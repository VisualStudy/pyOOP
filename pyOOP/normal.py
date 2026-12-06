import unicodedata as ud

# A = "café"
# B = "cafe" + chr(769)

# x = ud.normalize("NFC", A)
# y = ud.normalize("NFC", B)

# print(x == y)

A = "café"
B = "cafe" + chr(769)
print(A == B)


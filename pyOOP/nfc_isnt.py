# import unicodedata as ud

# a = "apple"
# b = "аpple"

# print(ud.normalize("NFC", a) ==
#       ud.normalize("NFC", b))

print("apple".isascii())
print("аpple".isascii())
print("한".isascii())
print("".isascii())

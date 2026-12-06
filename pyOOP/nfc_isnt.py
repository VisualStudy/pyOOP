# import unicodedata as ud

# a = "apple"
# b = "аpple"

# print(ud.normalize("NFC", a) ==
#       ud.normalize("NFC", b))

# print("진짜 apple:", "apple".isascii())
# print("키릴 apple:", "аpple".isascii())
# print("한글:", "한".isascii())
# print("빈 문자열:", "".isascii())

# print("student01".isalnum())
# print("student_01".isalnum())
# print("한글１２".isalnum())
# print("".isalnum())

a = "apple"
b = "аpple"
print(a.isascii() and a.isalnum())
print(b.isascii() and b.isalnum())

import unicodedata as ud

a = "한"
b = ud.normalize("NFD", a)
c = ud.normalize("NFC", b)

print("원본:", a)
print("분해:", b)
print("결합:", c)
print("원본과 재결합한 결과의 동등성:", a == c)


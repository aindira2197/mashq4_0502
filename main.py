
# 1
try:
    son = int(input("Son kirit: "))
except ValueError:
    print("Son kirit")

# 2
try:
    son = int(input("Son kirit: "))
    son2 = int(input("Son kirit: "))
    print(f"Natija: {son / son2}")
except ZeroDivisionError:
    print("Nolga bo'lib bo'lmaydi!")

#3
royxat = [1, 2, 3, 4, 5]
try:
    ind = int(input("Index kirit: "))
    print(royxat.index(ind))
except IndexError:
    print("Index xato kiritildi")

# 4
dictionary = {
    "olma": "qizil",
    "olcha": "qizil",
    "nok": "sariq"
}
try:
    kalit = input("kalit kirit: ")
    print(dictionary[kalit])
except KeyError:
    print("Kalit topilmadi")

# 5
try:
    soz = input("Kirit: ")
    son = int(soz)
    print(son)
except ValueError:
    print("Bu matnni songa aylantirib bo'lmaydi!")

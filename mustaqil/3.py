try:
    mevalar = ["olma", "banan", "gilos"]
    n = int(input("Indeks kiriting: "))
    print(mevalar[n])
except IndexError:
    print("XAto!")
except ValueError:
    print("Xato!")
try:
    son = int(input("Yoshingizni kiriting: "))
    print("Yoshingiz:", son)
except ValueError as v:
    print(f"Xato ({v})")

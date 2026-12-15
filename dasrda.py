# from datetime import datetime, date, time, timedelta

# # 1. Bugungi sana va vaqt
# now = datetime.now()
# print("Hozirgi vaqt:", now)

# # 2. Faqat sana
# today = date.today()
# print("Bugungi sana:", today)

# # 3. Faqat vaqt
# my_time = time(14, 30, 15)
# print("Vaqt:", my_time)

# # 4. Maxsus sana va vaqt
# my_datetime = datetime(2025, 6, 4, 10, 45)
# print("Maxsus sana-vaqt:", my_datetime)

# # 5. Timedelta: 10 kun qo‘shish
# after_10_days = today + timedelta(days=10)
# print("10 kundan keyin:", after_10_days)

# # 6. Timedelta: 5 soat ayirish
# before_5_hours = now - timedelta(hours=5)
# print("5 soat oldin:", before_5_hours)

# # 7. Formatlash: sana va vaqtni o‘zgartirish
# formatted = now.strftime("%d/%m/%Y, %H:%M:%S")
# print("Formatlangan sana-vaqt:", formatted)

# # 8. Matndan datetime olish
# date_string = "04/06/2025 14:30"
# converted_date = datetime.strptime(date_string, "%d/%m/%Y %H:%M")
# print("Matndan sana:", converted_date)

# ilmiy_kalk.py — Ilmiy kalkulyator moduli
# import math

# # ── Asosiy amallar ──
# def qo_sh(a, b): return a + b
# def ayr(a, b): return a - b
# def ko_pay(a, b): return a * b
# def bo_l(a, b):
#     return a / b if b != 0 else "Xato: 0 ga bo'lib bo'lmaydi"

# # ── Ilmiy amallar ──
# def daraja(asos, ko_rsatkich):
#     """Asos^ko'rsatkich hisoblaydi"""
#     return math.pow(asos, ko_rsatkich)

# def kvadrat_ildiz(son):
#     """Musbat sonning kvadrat ildizini qaytaradi"""
#     if son < 0:
#         return "Xato: Manfiy sondan ildiz bo'lmaydi"
#     return math.sqrt(son)

# def faktorial(n):
#     """n! hisoblaydi. n manfiy bo'lmasligi kerak."""
#     if n < 0:
#         return "Xato: Manfiy sondan faktorial yo'q"
#     return math.factorial(n)

# def foiz(son, p):
#     """Sonning p foizini hisoblaydi"""
#     return (son * p) / 100

# if __name__ == "__main__":
#     print("🧮 Ilmiy kalkulyator tayyor!")
#     print(f"2^10 = {daraja(2,10):.0f}")
#     print(f"√144 = {kvadrat_ildiz(144):.0f}")
#     print(f"10! = {faktorial(10)}")
#     print(f"500 ning 18% = {foiz(500,18)}")

# ilmiy_kalk.py — Ilmiy kalkulyator moduli
import math

# ── Asosiy amallar ──
def qo_sh(a, b): return a + b
def ayr(a, b): return a - b
def ko_pay(a, b): return a * b
def bo_l(a, b):
    return a / b if b != 0 else "Xato: 0 ga bo'lib bo'lmaydi"

# ── Ilmiy amallar ──
def daraja(asos, ko_rsatkich):
    """Asos^ko'rsatkich hisoblaydi"""
    return math.pow(asos, ko_rsatkich)

def kvadrat_ildiz(son):
    """Musbat sonning kvadrat ildizini qaytaradi"""
    if son < 0:
        return "Xato: Manfiy sondan ildiz bo'lmaydi"
    return math.sqrt(son)

def faktorial(n):
    """n! hisoblaydi. n manfiy bo'lmasligi kerak."""
    if n < 0:
        return "Xato: Manfiy sondan faktorial yo'q"
    return math.factorial(n)

def foiz(son, p):
    """Sonning p foizini hisoblaydi"""
    return (son * p) / 100

if __name__ == "__main__":
    print("🧮 Ilmiy kalkulyator tayyor!")
    print(f"2^10 = {daraja(2,10):.0f}")
    print(f"√144 = {kvadrat_ildiz(144):.0f}")
    print(f"10! = {faktorial(10)}")
    print(f"500 ning 18% = {foiz(500,18)}")

try: 
    son = int(input("Son kiriting: "))
    result =100/son
except ZeroDivisionError:
    print("XAtolik! 0 kirita olmaysiz.")
except ValueError:
    print("Int type dagi malumot kiritia olasiz.")
else: 
    print(f"Natija  =>  {result}")
